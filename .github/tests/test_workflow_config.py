"""Exercise the config script used by the shared workflow, without AWS calls."""

import json
import os
import shlex
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml


WORKFLOW = Path(__file__).resolve().parents[1] / "workflows/ci.yml"


def workflow_step(job, name):
    return next(
        step for step in yaml.safe_load(WORKFLOW.read_text())["jobs"][job]["steps"]
        if step.get("name") == name
    )


def configure(manifest, extra_env=None, cargo=False):
    step = workflow_step("ci", "Read platform.yml")
    script = step["run"].split("python3 << 'PYEOF'\n", 1)[1].rsplit("\nPYEOF", 1)[0]
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        (root / "platform.yml").write_text(yaml.safe_dump(manifest))
        if cargo:
            (root / "backend").mkdir()
            (root / "backend/Cargo.toml").write_text("[workspace]\nmembers = []\n")
        env = {
            "GITHUB_OUTPUT": str(root / "outputs"),
            "BROWSER_CONFIG": "{}",
            "TERRAFORM_PATTERNS_REF": "",
            "TERRAFORM_VARIABLES": "{}",
        }
        env.update(extra_env or {})
        previous = Path.cwd()
        try:
            os.chdir(root)
            with patch.dict(os.environ, env):
                exec(compile(script, str(WORKFLOW), "exec"), {})
            return dict(
                line.split("=", 1)
                for line in (root / "outputs").read_text().splitlines()
            )
        finally:
            os.chdir(previous)


class WorkflowConfigTests(unittest.TestCase):
    def test_terraform_variable_file_preserves_types_and_quoting(self):
        step = workflow_step("deploy", "Terraform deploy")
        command = shlex.split(step["run"].splitlines()[0])
        with tempfile.TemporaryDirectory() as temporary:
            for values in ({}, {"hostname": 'quoted"value', "schedule_enabled": False}):
                with patch.dict(
                    os.environ,
                    {
                        "RUNNER_TEMP": temporary,
                        "TERRAFORM_VARIABLES": json.dumps(values),
                    },
                ):
                    exec(compile(command[2], str(WORKFLOW), "exec"), {})
                self.assertEqual(
                    json.loads((Path(temporary) / "ahara.tfvars.json").read_text()),
                    values,
                )

    def test_existing_python_consumer_keeps_backend_src_defaults(self):
        output = configure({"project": "existing", "stack": ["python"]}, cargo=True)
        self.assertEqual(output["python_dir"], "backend")
        self.assertEqual(output["python_source_dir"], "src/")
        self.assertEqual(output["has_python"], "true")

    def test_non_python_consumer_stays_disabled(self):
        output = configure(
            {"project": "existing", "stack": ["typescript", "terraform"]}
        )
        self.assertEqual(output["has_python"], "false")

    def test_atlas_declares_its_actual_python_paths(self):
        output = configure(
            {
                "project": "atlas",
                "stack": ["python", "typescript", "terraform"],
                "python_dir": "tools/data",
                "python_source_dir": ".",
            },
            {
                "TERRAFORM_PATTERNS_REF": "a" * 40,
                "TERRAFORM_VARIABLES": json.dumps(
                    {"hostname": "atlas.ahara.io", "schedule_enabled": False}
                ),
            },
        )
        self.assertEqual(output["python_dir"], "tools/data")
        self.assertEqual(output["python_source_dir"], ".")
        self.assertEqual(output["has_terraform"], "true")

    def test_mutable_module_reference_is_rejected(self):
        with self.assertRaisesRegex(SystemExit, "commit SHA"):
            configure({"project": "atlas"}, {"TERRAFORM_PATTERNS_REF": "main"})

    def test_non_object_terraform_variables_are_rejected(self):
        with self.assertRaisesRegex(SystemExit, "JSON object"):
            configure({"project": "atlas"}, {"TERRAFORM_VARIABLES": "[]"})

    def test_malformed_terraform_variables_are_rejected(self):
        with self.assertRaises(json.JSONDecodeError):
            configure({"project": "atlas"}, {"TERRAFORM_VARIABLES": "not json"})


class WorkflowArtifactTests(unittest.TestCase):
    def test_rust_result_key_includes_source_tree_and_toolchain(self):
        step = workflow_step("ci", "Identify reusable Rust results")
        script = step["run"].split("python3 <<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory, "outputs")
            env = {
                "GITHUB_WORKSPACE": directory, "GITHUB_OUTPUT": str(output),
                "RUNNER_OS": "Linux", "RUNNER_ARCH": "X64", "ImageVersion": "1",
                "RUST_DIR": ".", "RUST_RESULT_INPUTS": "crates",
                "RUST_EXTRA_CI_COMMANDS": "make wasm-engine",
                "RUST_EXTRA_CI_ARTIFACTS": "packages/engine/dist",
                "BUILD_RELEASE": "true", "RUST_LAMBDAS": "[]",
                "RUST_BINARIES": '[{"bin":"atlas_server","image":"atlas"}]',
            }

            def fingerprint(tree, **overrides):
                def command(args, **kwargs):
                    return tree if args[0] == "git" else "tool version"

                output.unlink(missing_ok=True)
                with patch.dict(os.environ, {**env, **overrides}), patch.object(
                    subprocess, "check_output", side_effect=command
                ):
                    exec(compile(script, str(WORKFLOW), "exec"), {})
                digest, _, *paths, _ = output.read_text().splitlines()
                return digest, paths

            initial, paths = fingerprint(b"first blob and path")
            self.assertEqual(paths, ["coverage/lcov.info", "packages/engine/dist", "atlas/dist/atlas_server"])
            self.assertEqual(fingerprint(b"first blob and path")[0], initial)
            self.assertNotEqual(fingerprint(b"changed blob or path")[0], initial)
            self.assertNotEqual(fingerprint(b"first blob and path", ImageVersion="2")[0], initial)
            check_only, paths = fingerprint(b"first blob and path", BUILD_RELEASE="false")
            self.assertNotEqual(check_only, initial)
            self.assertEqual(paths, ["coverage/lcov.info", "packages/engine/dist"])

    def test_lambda_build_passes_only_declared_binaries(self):
        step = workflow_step("ci", "Build Rust lambdas")
        cargo = 'cargo() { printf "%s\n" "$CARGO_TARGET_DIR" "$@"; }\n'
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory, "target")
            target.mkdir()
            stale_link = target / "lambda"
            stale_link.symlink_to(Path(directory, "target-lambda", "lambda"))
            result = subprocess.run(
                ["bash", "-c", cargo + step["run"]],
                cwd=directory,
                env={**os.environ, "RUST_LAMBDAS": '["atlas_api", "atlas_worker"]'},
                check=True,
                text=True,
                capture_output=True,
            )
            self.assertFalse(stale_link.is_symlink())
            self.assertEqual(result.stdout.splitlines(), [
                "target-lambda", "lambda", "build", "--release", "--lambda-dir",
                str(stale_link), "--bin", "atlas_api", "--bin", "atlas_worker",
            ])

    def test_deploy_archive_keeps_paths_and_binary_mode(self):
        package = workflow_step("ci", "Package deploy artifacts")["run"]
        restore = workflow_step("deploy", "Restore deploy artifacts")["run"]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build, deploy, temp = (root / path for path in ("build", "deploy", "temp"))
            for path in (build, deploy, temp):
                path.mkdir()
            artifacts = {
                "target/lambda/atlas_api/bootstrap": b"api",
                "target/lambda/atlas_worker/bootstrap": b"worker",
                "atlas/dist/atlas_server": b"server",
                "frontend/dist/index.html": b"aws site",
                "atlas/frontend/dist/index.html": b"lan site",
            }
            for path, contents in artifacts.items():
                output = build / path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(contents)
                output.chmod(0o755 if path.endswith(("bootstrap", "atlas_server")) else 0o644)
            env = {**os.environ, "RUNNER_TEMP": str(temp), "DEPLOY_ARTIFACTS": "\n".join([
                *list(artifacts)[:3], "frontend/dist", "atlas/frontend/dist",
            ])}
            subprocess.run(["bash", "-c", package], cwd=build, env=env, check=True)
            download = temp / "deploy-build"
            download.mkdir()
            (temp / "deploy-build.tar").rename(download / "deploy-build.tar")
            subprocess.run(["bash", "-c", restore], cwd=deploy, env=env, check=True)
            for path, contents in artifacts.items():
                self.assertEqual((deploy / path).read_bytes(), contents)
                self.assertEqual((deploy / path).stat().st_mode, (build / path).stat().st_mode)
            self.assertNotEqual(subprocess.run(
                ["bash", "-c", package], cwd=build,
                env={**env, "DEPLOY_ARTIFACTS": "frontend/missing"}, capture_output=True,
            ).returncode, 0)

    def test_only_current_main_build_enables_deploy_writes(self):
        gate = workflow_step("deploy", "Check that this build is still current")["run"]
        git = 'git() { printf "%s\trefs/heads/main\n" "$MAIN_HEAD"; }\n'
        with tempfile.TemporaryDirectory() as directory:
            for head in ("current", "newer"):
                with self.subTest(head=head):
                    output = Path(directory, head)
                    subprocess.run(
                        ["bash", "-c", git + gate], check=True, capture_output=True,
                        env={**os.environ, "MAIN_HEAD": head, "GITHUB_SHA": "current", "GITHUB_ENV": str(output)},
                    )
                    if head == "current":
                        self.assertEqual(output.read_text(), "DEPLOY_WRITES=true\n")
                    else:
                        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
