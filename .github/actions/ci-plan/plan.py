"""Resolve platform.yml once. Each matrix entry owns its workspace and outputs."""

import json
import os
from pathlib import Path
import re

import yaml


def paths(value):
    result = []
    for entry in value.splitlines():
        if not entry:
            continue
        if not re.fullmatch(r"[A-Za-z0-9_./-]+", entry) or any(
            part in {"", ".", "..", ".git"} for part in entry.split("/")
        ):
            raise ValueError(f"Invalid repository path: {entry!r}")
        result.append(entry)
    return result


def require(mapping, *keys):
    if not isinstance(mapping, dict):
        raise ValueError("Expected a mapping")
    for key in keys:
        if not isinstance(mapping.get(key), str) or not mapping[key].strip():
            raise ValueError(f"Missing required setting: {key}")


def normalize(cfg, browser):
    require(cfg, "project")
    stack = cfg["stack"]
    supported = {
        "rust",
        "typescript",
        "python",
        "android",
        "terraform",
        "vendor",
        "nix",
    }
    if not isinstance(stack, list) or not stack or set(stack) - supported:
        raise ValueError(f"Unsupported platform stack: {stack}")

    if "rust_dir" not in cfg:
        manifests = []
        for directory, dirs, files in os.walk("."):
            dirs[:] = [
                d for d in dirs if d not in {".git", "node_modules", "target", ".venv"}
            ]
            if "Cargo.toml" in files:
                manifests.append(Path(directory))
                dirs.clear()
        cfg["rust_dir"] = str(
            min(manifests, key=lambda p: (len(p.parts), p), default="backend")
        )
    python_dir = cfg["rust_dir"]
    if (
        Path("pyproject.toml").exists()
        and not (Path(python_dir) / "pyproject.toml").exists()
    ):
        python_dir = "."
    cfg.setdefault("python_dir", python_dir)
    cfg.setdefault("python_source_dir", "src/")
    cfg.setdefault("typescript_dir", browser.get("directory", "frontend"))
    cfg["browser"] = browser
    if "android" in stack:
        require(cfg.get("android"), "dir", "ci_task")
    if cfg.get("fdroid"):
        if "android" not in stack:
            raise ValueError("F-Droid requires the android stack")
        require(
            cfg["fdroid"],
            "app_id",
            "repo_name",
            "repo_description",
            "hostname",
            "apk_glob",
            "metadata_path",
        )
    dashboards = (cfg.get("observability") or {}).get("dashboards") or {}
    if dashboards:
        require(dashboards, "path", "folder_uid", "folder_title")
        if not isinstance(dashboards.setdefault("prune", True), bool):
            raise ValueError("dashboard prune must be a boolean")
    cfg["dashboards"] = dashboards

    cfg.setdefault("truenas_images", True)
    cfg.setdefault("truenas_compose_path", "compose.yaml")
    cfg.setdefault("nas_k3s", False)
    cfg.setdefault("nas_k3s_dir", "infrastructure/k3s")
    cfg.setdefault("nas_k3s_images", False)
    if cfg.get("truenas") and cfg.get("nas_k3s"):
        raise ValueError("Cannot enable both truenas and nas_k3s")
    if cfg["nas_k3s"]:
        k3s_paths = paths(cfg["nas_k3s_dir"])
        if len(k3s_paths) != 1:
            raise ValueError(f"Invalid nas_k3s_dir: {cfg['nas_k3s_dir']!r}")
        cfg["nas_k3s_dir"] = k3s_paths[0]
    cfg["compose_checks"] = cfg.get("truenas_compose_check_paths") or (
        [cfg["truenas_compose_path"]] if cfg.get("truenas") else []
    )
    roles = cfg.get("truenas_roles_anywhere") or {}
    if not isinstance(roles, dict):
        raise ValueError("truenas_roles_anywhere must be a mapping")
    cfg["roles"] = []
    for name, role in roles.items():
        prefix = (role or {}).get(
            "env_prefix"
        ) or f"AWS_RA_{name.upper().replace('-', '_')}"
        identity = {"name": name, "env_prefix": prefix}
        require(identity, "name", "env_prefix")
        cfg["roles"].append(identity)

    rust = cfg.get("rust_artifacts") or {}
    cfg["lambdas"] = rust.get("lambdas") or []
    cfg["binaries"] = rust.get("binaries") or []
    cfg["images"] = cfg.get("images") or []
    content = cfg.get("content_addressed_images") or []
    if not isinstance(content, list) or any(
        not isinstance(i, str) or not i.strip() for i in content
    ):
        raise ValueError("content_addressed_images must be a list of names")
    if set(content) - set(cfg["images"]):
        raise ValueError("content_addressed_images entries missing from images")
    if set(content) & {b["image"] for b in cfg["binaries"]}:
        raise ValueError(
            "content_addressed_images cannot receive per-commit rust binaries"
        )
    cfg["content_addressed_images"] = content
    return cfg


def plan(cfg, env):
    ref = env.get("TERRAFORM_PATTERNS_REF")
    if ref and not re.fullmatch(r"[a-f0-9]{40}", ref):
        raise ValueError("terraform_patterns_ref must be a full lowercase commit SHA")
    if not isinstance(json.loads(env.get("TERRAFORM_VARIABLES", "{}")), dict):
        raise ValueError("terraform_variables must be a JSON object")
    browser = json.loads(env["BROWSER_CONFIG"])
    if browser["enabled"] != bool(browser["engines"]):
        raise ValueError("Inconsistent browser detection")
    cfg = normalize(cfg, browser)
    stack = cfg["stack"]
    release = env["BUILD_RELEASE"] == "true"
    jobs = []
    products = []

    def add(task, *, engine="", product=False, rust=""):
        publish = release and product
        jobs.append(dict(task=task, engine=engine, publish=publish, rust=rust))
        if publish:
            products.append(task)

    root = Path(cfg["rust_dir"])
    cfg["linux_files"] = [
        str(root / "target/lambda" / name / "bootstrap") for name in cfg["lambdas"]
    ] + [str(Path(b["image"]) / "dist" / b["bin"]) for b in cfg["binaries"]]
    cfg["extra_files"] = paths(env.get("RUST_EXTRA_CI_ARTIFACTS", ""))
    cfg["deploy_files"] = paths(env.get("DEPLOY_ARTIFACTS", ""))
    cfg["rust_inputs"] = paths(env.get("RUST_RESULT_INPUTS", ""))

    if toolchain := cfg.get("rust_extra_toolchain"):
        if not re.fullmatch(r"nightly-\d{4}-\d{2}-\d{2}", toolchain):
            raise ValueError("rust_extra_toolchain must pin a dated nightly")
    for task, exclusions in cfg.get("rust_result_excludes", {}).items():
        if task not in {"linux", "extra", "coverage"} or not isinstance(
            exclusions, list
        ):
            raise ValueError("Invalid rust_result_excludes")
        if paths("\n".join(exclusions)) != exclusions:
            raise ValueError("Invalid exclusion path")
    if "rust" in stack:
        add("rust-lint", rust="lint")
        add("rust-coverage", rust="coverage")
        if release and cfg["linux_files"]:
            add("linux", rust="linux", product=True)
    # Existing hooks can generate files used by type checking, bundling or
    # deployment. Run them once in that consumer's workspace.
    hook = "rust" in stack and bool(env.get("RUST_EXTRA_CI_COMMANDS"))
    if "typescript" in stack:
        add("frontend", product=True, rust="extra" if hook else "")
    elif hook:
        add("extra", rust="extra", product=bool(cfg["extra_files"]))
    for engine in browser["engines"]:
        add(f"browser-{engine}", engine=engine)
    for task in ("python", "android", "nix", "terraform", "vendor"):
        if task in stack:
            product = (
                task == "python" and Path("scripts/build-lambda.sh").is_file()
            ) or (task == "android" and bool(cfg.get("fdroid")))
            add(task, product=product)
    if cfg["nas_k3s"]:
        add("k3s")
    if (
        release
        and "python" in stack
        and "python" not in products
        and not cfg["lambdas"]
    ):
        raise ValueError("Missing scripts/build-lambda.sh for Python deployment")
    if not jobs:
        raise ValueError("No CI tasks selected")
    return {"config": cfg, "matrix": {"include": jobs}, "products": products}


if __name__ == "__main__":
    result = plan(yaml.safe_load(Path("platform.yml").read_text()), os.environ)
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        for key, value in result.items():
            print(f"{key}={json.dumps(value, separators=(',', ':'))}", file=output)
    print(json.dumps(result["matrix"], indent=2))
