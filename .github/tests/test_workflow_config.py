"""Exercise the same plan, product, and deployment code as the reusable workflow."""

import importlib.util
import itertools
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import yaml


ROOT = Path(__file__).resolve().parents[1]
JOBS = yaml.safe_load((ROOT / "workflows/ci.yml").read_text())["jobs"]


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


plan = load(ROOT / "actions/ci-plan/plan.py")
nix_select = load(ROOT / "actions/ci-nix/select_checks.py")
rust = load(ROOT / "actions/ci-rust/rust.py")
product = load(ROOT / "actions/ci-product/package.py")
browser = load(ROOT / "actions/browser-config/config.py")


def step(job, name):
    return next(s for s in JOBS[job]["steps"] if s.get("name") == name)


def configure(stack, env=None, **cfg):
    return plan.plan(
        {"project": "sample", "stack": stack, **cfg},
        {
            "BROWSER_CONFIG": '{"enabled":false,"engines":[]}',
            "BUILD_RELEASE": "true",
            **(env or {}),
        },
    )


def mixed(**env):
    return configure(
        ["rust", "typescript", "terraform"],
        {
            "RUST_EXTRA_CI_COMMANDS": "make wasm",
            "RUST_EXTRA_CI_ARTIFACTS": "packages/engine/dist",
            "RUST_RESULT_INPUTS": "crates\nMakefile",
            **env,
        },
        rust_dir=".",
        rust_artifacts={
            "lambdas": ["api", "worker"],
            "binaries": [{"bin": "server", "image": "atlas"}],
        },
        rust_result_excludes={"linux": ["Makefile"], "extra": ["crates/server.rs"]},
    )


class Checkout(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        self.root = Path(temp.name)
        os.chdir(self.root)

    def write(self, path, text="data"):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path


class Planning(Checkout):
    def test_mixed_build_selects_one_linux_job_and_one_web_prerequisite(self):
        result = mixed()
        jobs = result["matrix"]["include"]
        self.assertEqual(
            [j["task"] for j in jobs],
            ["rust-lint", "rust-coverage", "linux", "frontend", "terraform"],
        )
        self.assertEqual(
            [j["task"] for j in jobs if j["rust"] == "extra"], ["frontend"]
        )
        self.assertEqual(result["products"], ["linux", "frontend"])
        self.assertEqual(JOBS["ci"]["needs"], "plan")
        self.assertFalse(JOBS["ci"]["strategy"]["fail-fast"])
        self.assertEqual(JOBS["ci"]["permissions"], {"contents": "read"})
        self.assertNotIn("quality", JOBS["deploy"]["needs"])
        self.assertEqual(JOBS["report"]["if"], "always()")

    def test_checks_only_keep_web_prerequisite(self):
        result = mixed(BUILD_RELEASE="false")
        self.assertFalse(result["products"])
        self.assertEqual(
            [j["rust"] for j in result["matrix"]["include"] if j["rust"]],
            ["lint", "coverage", "extra"],
        )

    def test_browser_matrix_uses_same_directory_and_all_engines(self):
        self.write("platform.yml", "project: sample\nstack: [typescript]\n")
        self.write(
            "backend-ui/package.json", '{"scripts":{"test:browser":"run-tests"}}'
        )
        detected = browser.detect(self.root)
        result = configure(["typescript"], {"BROWSER_CONFIG": json.dumps(detected)})
        self.assertEqual(result["config"]["typescript_dir"], "backend-ui")
        self.assertEqual(
            [j["engine"] for j in result["matrix"]["include"]],
            ["", "chromium", "firefox", "webkit"],
        )
        with self.assertRaises(ValueError):
            configure(
                ["typescript"], {"BROWSER_CONFIG": '{"enabled":true,"engines":[]}'}
            )

    def test_python_defaults_and_overrides(self):
        self.write("backend/Cargo.toml")
        self.write("scripts/build-lambda.sh")
        result = configure(["python"])
        self.assertEqual(result["config"]["python_dir"], "backend")
        self.assertEqual(result["config"]["python_source_dir"], "src/")
        self.assertEqual(result["products"], ["python"])
        cfg = configure(
            ["python", "terraform"], python_dir="tools/data", python_source_dir="."
        )["config"]
        self.assertEqual(
            (cfg["python_dir"], cfg["python_source_dir"]), ("tools/data", ".")
        )
        Path("scripts/build-lambda.sh").unlink()
        self.write("pyproject.toml")
        mixed_python = configure(
            ["python", "rust"], rust_artifacts={"lambdas": ["api"]}
        )
        self.assertEqual(mixed_python["config"]["python_dir"], ".")
        self.assertEqual(mixed_python["products"], ["linux"])
        with self.assertRaises(ValueError):
            configure(["python"])

    def test_non_building_callers(self):
        for stack in (["nix"], ["vendor"], ["terraform"], ["nix", "terraform"]):
            result = configure(stack)
            self.assertEqual(result["products"], [])
            self.assertEqual([j["task"] for j in result["matrix"]["include"]], stack)

    def test_nas_k3s_planning_and_validation(self):
        result = configure(["vendor"], nas_k3s=True, images=["secret-fetch"])
        self.assertEqual(
            [j["task"] for j in result["matrix"]["include"]], ["vendor", "k3s"]
        )
        self.assertEqual(result["config"]["nas_k3s_dir"], "infrastructure/k3s")
        self.assertEqual(result["config"]["compose_checks"], [])
        deploy_steps = [s.get("name") for s in JOBS["deploy"]["steps"]]
        self.assertGreater(
            deploy_steps.index("Deploy K3s"),
            deploy_steps.index("Build and push Docker images"),
        )
        self.assertNotIn("Deploy TrueNAS", deploy_steps)
        with self.assertRaises(ValueError):
            configure(["vendor"], truenas=True)
        with self.assertRaises(ValueError):
            configure(["vendor"], nas_k3s=True, nas_k3s_dir="../escape")

    def test_tecton_manifest_adds_architecture_task_only_when_present(self):
        without = configure(["rust"], rust_artifacts={})
        self.assertNotIn(
            "architecture", [j["task"] for j in without["matrix"]["include"]]
        )
        self.write("tecton.toml", '[project]\nname = "sample"\n')
        with_tecton = configure(["rust"], rust_artifacts={})
        tasks = [j["task"] for j in with_tecton["matrix"]["include"]]
        self.assertEqual(tasks, ["rust-lint", "rust-coverage", "architecture"])
        self.assertEqual(with_tecton["products"], [])
        arch_step = step("ci", "Check architecture")
        self.assertEqual(arch_step["if"], "matrix.task == 'architecture'")
        self.assertEqual(arch_step["uses"], "chris-arsenault/tecton@main")

    def test_diff_globbing_skips_docs_and_scopes_multi_stack_work(self):
        # README / docs-only edits skip all CI jobs and all deploy steps
        doc_only = configure(
            ["rust", "typescript", "terraform"],
            {
                "DIFF_AVAILABLE": "true",
                "CHANGED_FILES": "README.md\ndocs/architecture.md\nAGENTS.md\n",
            },
            rust_artifacts={"lambdas": ["api"]},
        )
        self.assertEqual(doc_only["matrix"]["include"], [])
        self.assertFalse(doc_only["has_jobs"])
        self.assertFalse(doc_only["deploy_needed"])
        self.assertFalse(any(doc_only["deploy_steps"].values()))

        # Frontend-only edit on a Rust+TS+TF PR skips Rust lint/coverage and Terraform
        fe_pr = configure(
            ["rust", "typescript", "terraform"],
            {
                "BUILD_RELEASE": "false",
                "DIFF_AVAILABLE": "true",
                "CHANGED_FILES": "frontend/src/App.tsx\n",
            },
            rust_dir="backend",
            rust_artifacts={"lambdas": ["api"]},
        )
        self.assertEqual([j["task"] for j in fe_pr["matrix"]["include"]], ["frontend"])
        self.assertFalse(fe_pr["deploy_needed"])

        # Terraform-only edit on a nix+terraform appliance (ahara-vpn) skips nix & release_branch
        vpn_tf = configure(
            ["nix", "terraform"],
            {
                "BUILD_RELEASE": "true",
                "RELEASE_BRANCH": "release",
                "DIFF_AVAILABLE": "true",
                "CHANGED_FILES": "infrastructure/terraform/main.tf\n",
            },
        )
        self.assertEqual([j["task"] for j in vpn_tf["matrix"]["include"]], ["terraform"])
        self.assertTrue(vpn_tf["deploy_steps"]["terraform"])
        self.assertFalse(vpn_tf["deploy_steps"]["release_branch"])

        # Nix-only edit on ahara-vpn skips terraform apply and advances release
        vpn_nix = configure(
            ["nix", "terraform"],
            {
                "BUILD_RELEASE": "true",
                "RELEASE_BRANCH": "release",
                "DIFF_AVAILABLE": "true",
                "CHANGED_FILES": "hosts/gateway/site.nix\n",
            },
        )
        self.assertEqual([j["task"] for j in vpn_nix["matrix"]["include"]], ["nix"])
        self.assertFalse(vpn_nix["deploy_steps"]["terraform"])
        self.assertTrue(vpn_nix["deploy_steps"]["release_branch"])

        # Global invalidator (platform.yml) fails open and runs every stack
        glob_inv = configure(
            ["rust", "typescript", "terraform"],
            {
                "BUILD_RELEASE": "false",
                "DIFF_AVAILABLE": "true",
                "CHANGED_FILES": "platform.yml\n",
            },
            rust_dir="backend",
        )
        self.assertEqual(
            [j["task"] for j in glob_inv["matrix"]["include"]],
            ["rust-lint", "rust-coverage", "frontend", "terraform"],
        )

    def test_nix_select_checks_diff_globbing_and_drivers(self):
        manifest = {
            "fast": [".#checks.x86_64-linux.site-validation", ".#checks.x86_64-linux.unit-wiring"],
            "vm": [
                {
                    "name": "nas-vm-core",
                    "attr": ".#checks.x86_64-linux.nas-vm-core",
                    "globs": ["hosts/nas/network.nix", "scripts/console-api/**"],
                },
                {
                    "name": "nas-vm-k3s",
                    "attr": ".#checks.x86_64-linux.nas-vm-k3s",
                    "globs": ["hosts/nas/k3s.nix", "hosts/nas/postgres.nix"],
                },
            ],
        }
        # Console API edit selects ONLY nas-vm-core and builds its .driver in fast gate
        res = nix_select.select(manifest, ["scripts/console-api/nas_console_api.py"], True)
        self.assertEqual(res["vm"], [".#checks.x86_64-linux.nas-vm-core"])
        self.assertIn(".#checks.x86_64-linux.nas-vm-core.driver", res["fast"])
        self.assertNotIn(".#checks.x86_64-linux.nas-vm-k3s.driver", res["fast"])

        # Unmatched non-VM edit (e.g. console UI or helper script) runs fast gate only
        res_none = nix_select.select(manifest, ["console/src/App.tsx"], True)
        self.assertEqual(res_none["vm"], [])
        self.assertEqual(
            res_none["fast"],
            [".#checks.x86_64-linux.site-validation", ".#checks.x86_64-linux.unit-wiring"],
        )

        # flake.lock or diff_available=False selects ALL VMs
        res_all = nix_select.select(manifest, ["flake.lock"], True)
        self.assertEqual(len(res_all["vm"]), 2)
        res_failopen = nix_select.select(manifest, [], False)
        self.assertEqual(len(res_failopen["vm"]), 2)

        # CLI output must be safely eval-able in bash with multiple attrs
        self.write("ci/checks.json", json.dumps(manifest))
        script = str(ROOT / "actions/ci-nix/select_checks.py")
        out = subprocess.check_output(
            [
                "bash",
                "-ec",
                f'eval "$(python3 {script})"; printf "%s\\n%s\\n%s\\n" "$LEGACY" "$FAST_ATTRS" "$VM_ATTRS"',
            ],
            env={**os.environ, "DIFF_AVAILABLE": "true", "CHANGED_FILES": "flake.lock"},
            text=True,
        )
        legacy, fast_attrs, vm_attrs = out.rstrip("\n").split("\n")
        self.assertEqual(legacy, "false")
        self.assertEqual(len(fast_attrs.split()), 4)
        self.assertEqual(len(vm_attrs.split()), 2)

    def test_malformed_inputs(self):
        for env in [
            {"TERRAFORM_PATTERNS_REF": "main"},
            {"TERRAFORM_VARIABLES": "[]"},
            {"TERRAFORM_VARIABLES": "bad json"},
            {"DEPLOY_ARTIFACTS": "../oops"},
            {"RUST_RESULT_INPUTS": "/tmp"},
        ]:
            with self.subTest(env=env), self.assertRaises(ValueError):
                mixed(**env)
        for cfg in [
            dict(stack=["other"]),
            dict(stack=["android"]),
            dict(stack=[]),
            dict(
                stack=["vendor"],
                images=["app"],
                content_addressed_images=["app"],
                rust_artifacts={"binaries": [{"image": "app", "bin": "api"}]},
            ),
        ]:
            with self.subTest(cfg=cfg), self.assertRaises(ValueError):
                configure(**cfg)

    def test_terraform_json_and_pinned_reference(self):
        values = {"hostname": 'quoted"value', "enabled": False}
        configure(
            ["terraform"],
            {
                "TERRAFORM_PATTERNS_REF": "b" * 40,
                "TERRAFORM_VARIABLES": json.dumps(values),
            },
        )
        steps = yaml.safe_load(
            (ROOT / "actions/apply-terraform/action.yml").read_text()
        )["runs"]["steps"]
        script = next(s["run"] for s in steps if s.get("name") == "Terraform deploy")
        subprocess.run(
            ["bash", "-ec", script.splitlines()[0]],
            check=True,
            env={
                **os.environ,
                "RUNNER_TEMP": str(self.root),
                "TERRAFORM_VARIABLES": json.dumps(values),
            },
        )
        self.assertEqual(json.loads(Path("ahara.tfvars.json").read_text()), values)


class Products(Checkout):
    def test_source_tool_and_hook_invalidation(self):
        cfg = mixed()["config"]

        def keys(
            server="server", make="make", common="common", tool="v1", hook="make wasm"
        ):
            files = {
                "platform.yml": "manifest",
                "crates/lib.rs": common,
                "crates/server.rs": server,
                "Makefile": make,
            }
            tree = b"".join(
                f"{value}\t{path}\0".encode() for path, value in files.items()
            )
            with patch.object(subprocess, "check_output", return_value=tree):
                return {
                    t: rust.fingerprint(t, cfg, [tool] if t == "coverage" else [], hook)
                    for t in ("linux", "extra", "coverage", "lint")
                }

        original = keys()
        self.assertEqual(keys(), original)
        for kwargs, changed in [
            ({"server": "new"}, {"linux", "coverage", "lint"}),
            ({"make": "new"}, {"extra", "coverage", "lint"}),
            ({"common": "new"}, set(original)),
            ({"tool": "v2"}, {"coverage"}),
            ({"hook": "changed"}, {"extra"}),
        ]:
            other = keys(**kwargs)
            self.assertEqual({t for t in original if original[t] != other[t]}, changed)
        cfg["rust_inputs"] = ["missing"]
        with self.assertRaisesRegex(ValueError, "not tracked"):
            keys()
        cfg["rust_inputs"] = []
        self.assertFalse(any(keys().values()))

    def test_mixed_and_native_release_each_invoke_cargo_once(self):
        for combined in (True, False):
            cfg = mixed()["config"]
            if not combined:
                cfg["lambdas"] = []
            source = (
                "target/lambda/server/bootstrap"
                if combined
                else "target/release/server"
            )
            self.write(source).chmod(0o755)
            with patch.object(subprocess, "run") as run:
                rust.release(cfg)
            run.assert_called_once()
            cmd = run.call_args.args[0]
            self.assertEqual(
                cmd[cmd.index("--bin") :],
                [
                    arg
                    for name in [*cfg["lambdas"], "server"]
                    for arg in ("--bin", name)
                ],
            )
            self.assertEqual("lambda" in cmd, combined)
            self.assertTrue(os.access("atlas/dist/server", os.X_OK))
            if combined:
                self.assertIn(
                    "target-cpu=x86-64", run.call_args.kwargs["env"]["RUSTFLAGS"]
                )

    def test_lambda_only_selects_only_declared_binaries(self):
        cfg = configure(["rust"], rust_artifacts={"lambdas": ["api", "worker"]})[
            "config"
        ]
        Path("backend/target").mkdir(parents=True)
        Path("backend/target/lambda").symlink_to("old")
        with patch.object(subprocess, "run") as run:
            rust.release(cfg)
        self.assertFalse(Path("backend/target/lambda").is_symlink())
        self.assertEqual(
            run.call_args.args[0][-4:], ["--bin", "api", "--bin", "worker"]
        )
        with self.assertRaises(ValueError):
            rust.verify("linux", cfg)

    def test_roundtrip_across_fresh_checkouts_and_missing_archive(self):
        files = mixed()["config"]["linux_files"] + [
            "frontend/dist",
            "atlas/frontend/dist",
        ]
        result = mixed(DEPLOY_ARTIFACTS="\n".join(files))
        cfg = result["config"]
        Path("products").mkdir()
        for name in cfg["linux_files"]:
            self.write(name).chmod(0o755)
        for path in files[-2:]:
            self.write(path + "/index.html")
        for task in result["products"]:
            product.package(task, cfg, f"products/{task}.tar")
        Path("deploy").mkdir()

        def restore():
            return subprocess.run(
                ["bash", "-c", step("deploy", "Restore deploy artifacts")["run"]],
                cwd="deploy",
                capture_output=True,
                env={
                    **os.environ,
                    "RUNNER_TEMP": str(self.root),
                    "CONFIG": json.dumps(cfg),
                    "PRODUCTS": json.dumps(result["products"]),
                },
            )

        self.assertEqual(restore().returncode, 0)
        for path in cfg["linux_files"]:
            self.assertTrue(os.access(Path("deploy") / path, os.X_OK))
        self.assertTrue(Path("deploy/atlas/frontend/dist/index.html").is_file())
        Path("products/linux.tar").unlink()
        self.assertNotEqual(restore().returncode, 0)
        cfg["deploy_files"] = ["unbuilt"]
        with self.assertRaises(FileNotFoundError):
            product.package("frontend", cfg, "missing.tar")

    def test_additional_product_paths(self):
        cfg = configure(["typescript"])["config"]
        for path in [
            "frontend/build",
            "frontend/dist-relay",
            "build/site-internal",
            "backend/target/lambda-layers",
        ]:
            self.write(path + "/file")
            self.assertIn(Path(path), product.artifacts("frontend", cfg))
        zipfile = self.write(".cache/lambda.zip")
        self.assertEqual(product.artifacts("python", cfg), [zipfile])
        cfg.update(android={"dir": "android"}, fdroid={"apk_glob": "release/*.apk"})
        apk = self.write("android/release/app.apk")
        self.assertEqual(product.artifacts("android", cfg), [apk])


class Deployment(Checkout):
    def test_pull_release_runs_after_deploy_writes_and_before_reporting(self):
        publish = step("deploy", "Advance pull release")
        self.assertIs(JOBS["deploy"]["steps"][-1], publish)
        self.assertIn("deploy", JOBS["report"]["needs"])
        self.assertNotIn("report", JOBS["deploy"]["needs"])
        self.assertFalse(JOBS["report"].get("continue-on-error", False))
        self.assertFalse(publish.get("continue-on-error", False))
        self.assertEqual(
            publish["if"],
            "success() && env.DEPLOY_WRITES == 'true' && inputs.release_branch != '' "
            "&& github.event_name != 'pull_request' && fromJSON(env.DEPLOY_STEPS).release_branch",
        )
        self.assertEqual(publish["env"]["RELEASE_BRANCH"], "${{ inputs.release_branch }}")

    def test_pull_release_advances_only_the_requested_ref_for_current_main(self):
        script = step("deploy", "Advance pull release")["run"]

        def git(*args):
            return subprocess.check_output(["git", *args], text=True).strip()

        git("init", "-q", "-b", "main")
        git("init", "-q", "--bare", "remote.git")
        git("remote", "add", "origin", "remote.git")
        commits = []
        for name in ("older", "current"):
            git(
                "-c", "user.name=CI", "-c", "user.email=ci@example.org",
                "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", name,
            )
            commits.append(git("rev-parse", "HEAD"))
        older, current = commits
        git("push", "-q", "origin", "main")

        def publish(sha, branch):
            return subprocess.run(
                ["bash", "-c", script],
                env={
                    **os.environ,
                    "GITHUB_SHA": sha,
                    "RELEASE_BRANCH": branch,
                    "GITHUB_STEP_SUMMARY": "summary",
                },
                capture_output=True,
                text=True,
            )

        for branch in ("release", "node-release"):
            ref = "refs/heads/" + branch
            publish(older, branch).check_returncode()
            self.assertFalse(git("ls-remote", "origin", ref))
            publish(current, branch).check_returncode()
            self.assertEqual(git("ls-remote", "origin", ref).split()[0], current)
        self.assertNotEqual(publish(current, "main").returncode, 0)
        self.assertNotEqual(publish(current, "other").returncode, 0)
        # A failed push must fail deployment, even with reporting unavailable.
        git("--git-dir=remote.git", "update-ref", "refs/heads/main", older)
        self.assertNotEqual(publish(older, "release").returncode, 0)
        self.assertEqual(git("ls-remote", "origin", "refs/heads/release").split()[0], current)

    def test_deploy_requires_every_job_success_and_enabled_main(self):
        self.assertEqual(set(JOBS["deploy"]["needs"]), {"plan", "ci"})
        expr = JOBS["deploy"]["if"].removeprefix("${{").removesuffix("}}").strip()
        statuses = ["success", "failure", "skipped", "cancelled"]
        for detection, ci, deploy_needed, cancelled, enabled, ref in itertools.product(
            statuses,
            statuses,
            ["true", "false"],
            [True, False],
            [True, False],
            ["refs/heads/main", "refs/pull/1/merge"],
        ):
            evaluated = expr
            for key, value in {
                "needs.plan.result": detection,
                "needs.ci.result": ci,
                "needs.plan.outputs.deploy_needed": deploy_needed,
                "!cancelled()": not cancelled,
                "inputs.deploy": enabled,
                "github.ref": ref,
            }.items():
                evaluated = evaluated.replace(key, repr(value))
            actual = eval(
                "(" + evaluated.replace("&&", "and").replace("||", "or") + ")",
                {"__builtins__": {}},
            )
            self.assertEqual(
                actual,
                detection == "success"
                and ci in {"success", "skipped"}
                and deploy_needed == "true"
                and enabled
                and not cancelled
                and ref == "refs/heads/main",
            )

    def test_only_current_main_enables_every_deploy_write(self):
        gate = step("deploy", "Check that this build is still current")
        steps = JOBS["deploy"]["steps"]
        for s in steps[steps.index(gate) + 1 :]:
            self.assertIn("env.DEPLOY_WRITES == 'true'", s["if"])
        for head in ("current", "newer"):
            output = self.root / head
            subprocess.run(
                ["bash", "-c", 'git() { echo "$MAIN_HEAD"; }\n' + gate["run"]],
                check=True,
                env={
                    **os.environ,
                    "MAIN_HEAD": head,
                    "GITHUB_SHA": "current",
                    "GITHUB_ENV": str(output),
                    "GITHUB_STEP_SUMMARY": "summary",
                },
            )
            self.assertEqual(output.exists(), head == "current")
            if output.exists():
                self.assertEqual(output.read_text(), "DEPLOY_WRITES=true\n")

    def test_all_shared_actions_resolve_and_scripts_parse(self):
        steps = [s for j in JOBS.values() for s in j["steps"]]
        for file in (ROOT / "actions").glob("*/action.yml"):
            steps.extend(yaml.safe_load(file.read_text())["runs"]["steps"])
        for s in steps:
            prefix = "chris-arsenault/ahara/.github/actions/"
            if s.get("uses", "").startswith(prefix):
                name = s["uses"].removeprefix(prefix).split("@")[0]
                self.assertTrue(
                    (ROOT / "actions" / name / "action.yml").is_file(), name
                )
            if "run" in s and s.get("shell", "bash") == "bash":
                subprocess.run(["bash", "-n"], input=s["run"], text=True, check=True)


if __name__ == "__main__":
    unittest.main()
