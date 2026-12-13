"""Package only deliverables, never the general build workspace."""

import json
import os
from pathlib import Path
import tarfile


def artifacts(task, cfg):
    if task == "linux":
        return [Path(p) for p in cfg["linux_files"]]
    if task == "android":
        apks = list(Path(cfg["android"]["dir"]).glob(cfg["fdroid"]["apk_glob"]))
        if len(apks) != 1:
            raise ValueError("Expected one unsigned release APK")
        return apks
    if task == "python":
        candidates = [Path(".cache/lambda.zip"), Path(cfg["python_dir"]) / "dist"]
        return [p for p in candidates if p.exists()]
    if task == "extra":
        return [Path(p) for p in cfg["extra_files"]]
    if task != "frontend":
        raise ValueError(task)
    if cfg["deploy_files"]:
        return [Path(p) for p in cfg["deploy_files"] if p not in cfg["linux_files"]]
    web = Path(cfg["typescript_dir"])
    # Existing Vite projects use either dist/ or build/. Companion bundles,
    # editorial data and Lambda layers are separate Terraform inputs.
    site = web / "dist"
    if not site.is_dir():
        site = web / "build"
    companions = [
        *web.glob("dist-*"),
        Path("build/site-internal"),
        Path(cfg["rust_dir"]) / "target/lambda-layers",
    ]
    return [site, *(p for p in companions if p.is_dir())]


def package(task, cfg, target):
    files = artifacts(task, cfg)
    if not files:
        raise ValueError(f"No deployment artifacts for {task}")

    def checked(info):
        if not (info.isfile() or info.isdir() or info.islnk()):
            raise ValueError(f"Unexpected deployment archive entry: {info.name}")
        return info

    with tarfile.open(target, "w") as archive:
        for path in files:
            if (
                path.is_absolute()
                or ".." in path.parts
                or ".git" in path.parts
                or path == Path(".")
            ):
                raise ValueError(f"Invalid deployment path: {path}")
            if not path.resolve().is_relative_to(Path.cwd()):
                raise ValueError(f"Deployment path escapes checkout: {path}")
            print(f"Packaging {path}")
            archive.add(path, filter=checked)


if __name__ == "__main__":
    task = os.environ["TASK"]
    package(
        task,
        json.loads(os.environ["CONFIG"]),
        Path(os.environ["RUNNER_TEMP"]) / f"{task}.tar",
    )
