"""Each task owns one Cargo target tree. Only complete products can skip work."""

import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def outputs(task, cfg):
    if task == "lint" and not (
        cfg.get("rust_shared_crates_dir") or cfg.get("rust_telemetry_adoption")
    ):
        return ["ahara-rust-lint.ok"]
    if task == "coverage":
        return [str(Path(cfg["rust_dir"]) / "coverage/lcov.info")]
    if task == "linux":
        return cfg["linux_files"]
    if task == "extra":
        return cfg["extra_files"]
    return []


def fingerprint(task, cfg, tools, commands):
    # Only callers that declare their entire input closure can reuse results.
    files = outputs(task, cfg)
    if not files or not cfg["rust_inputs"]:
        return ""
    tree = subprocess.check_output(["git", "ls-tree", "-rz", "HEAD"])
    tracked = {
        os.fsdecode(entry.split(b"\t", 1)[1]): entry
        for entry in tree.split(b"\0")
        if entry
    }
    excludes = cfg.get("rust_result_excludes", {}).get(task, [])
    selected = {"platform.yml"}
    for path in cfg["rust_inputs"]:
        found = {
            name for name in tracked if name == path or name.startswith(path + "/")
        }
        if not found:
            raise ValueError(f"Rust result input is not tracked: {path}")
        selected.update(
            name
            for name in found
            if not any(name == skip or name.startswith(skip + "/") for skip in excludes)
        )
    signature = [
        task,
        tools,
        files,
        cfg["rust_dir"],
        commands if task == "extra" else "",
    ]
    digest = hashlib.sha256(json.dumps(signature).encode())
    digest.update(Path(__file__).read_bytes())
    digest.update(Path(__file__).with_name("action.yml").read_bytes())
    for name in sorted(selected):
        digest.update(b"\0" + tracked[name])
    return digest.hexdigest()


def identify(task, cfg):
    tools = [
        os.environ["RUNNER_OS"],
        os.environ["RUNNER_ARCH"],
        os.environ.get("ImageVersion") or os.environ["GITHUB_RUN_ID"],
    ]
    commands = [["rustc", "-Vv"], ["cargo", "-V"]]
    if task == "lint":
        commands.extend(
            [["cargo", "clippy", "--version"], ["cargo", "fmt", "--version"]]
        )
    if task == "coverage":
        commands.append(["cargo", "llvm-cov", "--version"])
    if task == "linux" and cfg["lambdas"]:
        tools.extend(version(package) for package in ("cargo-lambda", "ziglang"))
    if task == "extra":
        tools.append(cfg.get("rust_extra_toolchain"))
    for command in commands:
        tools.append(subprocess.check_output(command, cwd=cfg["rust_dir"], text=True))
    key = fingerprint(task, cfg, tools, os.environ["RUST_EXTRA_CI_COMMANDS"])
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print(
            "tools=" + hashlib.sha256(json.dumps(tools).encode()).hexdigest(), file=out
        )
        if key:
            print(f"digest={key}", file=out)
            print("files<<FILES", *outputs(task, cfg), "FILES", sep="\n", file=out)


def release(cfg):
    root = Path(cfg["rust_dir"])
    names = dict.fromkeys([*cfg["lambdas"], *(b["bin"] for b in cfg["binaries"])])
    args = [arg for name in names for arg in ("--bin", name)]
    env = os.environ.copy()
    if cfg["lambdas"]:
        directory = root / "target/lambda"
        if directory.is_symlink():
            directory.unlink()
        # Mixed Linux deployments use the Lambda glibc baseline and a generic
        # CPU so a Docker host need not support Lambda-specific instructions.
        if cfg["binaries"]:
            env["RUSTFLAGS"] = (
                env.get("RUSTFLAGS", "") + " -Ctarget-cpu=x86-64"
            ).strip()
        command = [
            "cargo",
            "lambda",
            "build",
            "--release",
            "--lambda-dir",
            str(directory.absolute()),
        ]
    else:
        command = ["cargo", "build", "--release"]
    subprocess.run([*command, *args], cwd=root, env=env, check=True)
    for entry in cfg["binaries"]:
        name = entry["bin"]
        src = (
            root / "target/lambda" / name / "bootstrap"
            if cfg["lambdas"]
            else root / "target/release" / name
        )
        dst = Path(entry["image"]) / "dist" / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def run(task, cfg):
    root = Path(cfg["rust_dir"])
    if task == "linux":
        release(cfg)
    elif task == "extra":
        subprocess.run(
            ["bash", "-euo", "pipefail", "-c", os.environ["RUST_EXTRA_CI_COMMANDS"]],
            check=True,
        )
    elif task == "coverage":
        (root / "coverage").mkdir(exist_ok=True)
        subprocess.run(
            [
                "cargo",
                "llvm-cov",
                "--release",
                "--lib",
                "--lcov",
                "--output-path",
                "coverage/lcov.info",
            ],
            cwd=root,
            check=True,
        )
    elif task == "lint":
        subprocess.run(["cargo", "fmt", "--", "--check"], cwd=root, check=True)
        subprocess.run(
            [
                "cargo",
                "clippy",
                "--release",
                "--",
                "-D",
                "warnings",
                "-W",
                "clippy::cognitive_complexity",
            ],
            cwd=root,
            check=True,
        )
        if cfg.get("rust_telemetry_adoption"):
            subprocess.run(
                [
                    "cargo",
                    "install",
                    "--git",
                    "https://github.com/chris-arsenault/ahara-infra.git",
                    "ahara-lambda-telemetry",
                    "--bin",
                    "ahara-telemetry-adoption-check",
                    "--locked",
                    "--force",
                ],
                check=True,
            )
            subprocess.run(["ahara-telemetry-adoption-check", root], check=True)
        if shared := cfg.get("rust_shared_crates_dir"):
            for args in (
                ["clippy", "--workspace", "--", "-D", "warnings"],
                ["fmt", "--check"],
                ["test", "--workspace"],
            ):
                subprocess.run(["cargo", *args], cwd=shared, check=True)
        for marker in outputs(task, cfg):
            Path(marker).write_text("passed\n")
    else:
        raise ValueError(task)


def verify(task, cfg):
    for name in outputs(task, cfg):
        path = Path(name)
        if not path.exists() or (path.is_dir() and not any(path.iterdir())):
            raise ValueError(f"Missing Rust result: {name}")
        if task == "linux" and not os.access(path, os.X_OK):
            raise ValueError(f"Non-executable Rust product: {name}")


if __name__ == "__main__":
    {"identify": identify, "run": run, "verify": verify}[sys.argv[1]](
        os.environ["RUST_TASK"], json.loads(os.environ["CONFIG"])
    )
