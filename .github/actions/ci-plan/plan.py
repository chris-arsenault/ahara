"""Resolve platform.yml once. Each matrix entry owns its workspace and outputs.

Supports proportionate diff-globbing across every Ahara stack so documentation
edits never trigger Rust compilation, Docker builds, Terraform applies, or
QEMU VM boots, and multi-stack repos run only the checks and deploy steps
affected by changed files. Fails open (runs everything) whenever git diff
context is unavailable (initial commit, force-push, workflow_dispatch).
"""

import json
import os
from pathlib import Path
import re

import yaml


DOC_META_GLOBS = (
    "*.md",
    "**/README.md",
    "**/AGENTS.md",
    "**/CLAUDE.md",
    "docs/**",
    "LICENSE",
    "LICENSE.*",
    "CHANGELOG*",
    "CONTRIBUTING*",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    ".sulion-paste/**",
    ".qlty/**",
)

GLOBAL_INVALIDATOR_GLOBS = (
    "platform.yml",
    ".github/**",
)


def glob_to_regex(pattern):
    """Compile a git-style path glob supporting **, *, and ? to a regex."""
    pattern = pattern.strip().lstrip("./")
    parts = []
    i = 0
    n = len(pattern)
    while i < n:
        ch = pattern[i]
        if ch == "*":
            if i + 1 < n and pattern[i + 1] == "*":
                if i + 2 < n and pattern[i + 2] == "/":
                    parts.append("(?:.+/)?")
                    i += 3
                else:
                    parts.append(".*")
                    i += 2
            else:
                parts.append("[^/]*")
                i += 1
        elif ch == "?":
            parts.append("[^/]")
            i += 1
        else:
            parts.append(re.escape(ch))
            i += 1
    return re.compile("^" + "".join(parts) + "$")


def match_any(path, globs):
    norm = path.strip().lstrip("./")
    return any(glob_to_regex(g).match(norm) for g in globs)


def under_dir(path, directory):
    d = directory.strip().strip("/")
    if not d or d == ".":
        return True
    return path == d or path.startswith(d + "/")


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

    if cfg.get("truenas"):
        raise ValueError("truenas Komodo deploy has been retired; migrate to nas_k3s")
    cfg.setdefault("nas_k3s", False)
    cfg.setdefault("nas_k3s_dir", "infrastructure/k3s")
    cfg.setdefault("nas_k3s_images", False)
    if cfg["nas_k3s"]:
        k3s_paths = paths(cfg["nas_k3s_dir"])
        if len(k3s_paths) != 1:
            raise ValueError(f"Invalid nas_k3s_dir: {cfg['nas_k3s_dir']!r}")
        cfg["nas_k3s_dir"] = k3s_paths[0]
    cfg["compose_checks"] = cfg.get("compose_check_paths") or []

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


def classify_changes(cfg, changed_files):
    """Map changed repo-relative paths to affected stacks & deploy surfaces."""
    stack = set(cfg["stack"])
    explicit_inputs = set(cfg.get("rust_inputs") or []) | set(
        cfg.get("deploy_files") or []
    )

    def is_explicit_input(p):
        return any(under_dir(p, inp) for inp in explicit_inputs)

    non_doc = [
        p
        for p in changed_files
        if not (match_any(p, DOC_META_GLOBS) and not is_explicit_input(p))
    ]
    if not non_doc:
        return {
            "all": False,
            "doc_only": True,
            "rust": False,
            "frontend": False,
            "python": False,
            "android": False,
            "terraform": False,
            "k3s": False,
            "vendor": False,
            "nix": False,
            "architecture": False,
            "images": False,
            "dashboards": False,
            "migrations": False,
        }

    if any(match_any(p, GLOBAL_INVALIDATOR_GLOBS) for p in non_doc):
        return {"all": True, "doc_only": False}

    k3s_dir = cfg.get("nas_k3s_dir", "infrastructure/k3s").strip("/")
    ts_dir = cfg.get("typescript_dir", "frontend").strip("/")
    browser_dir = (cfg.get("browser") or {}).get("directory", "").strip("/")
    rust_dir = cfg.get("rust_dir", "backend").strip("/")
    rust_shared = (cfg.get("rust_shared_crates_dir") or "").strip("/")
    python_dir = cfg.get("python_dir", "backend").strip("/")
    android_dir = (cfg.get("android") or {}).get("dir", "android").strip("/")
    dashboards_path = (cfg.get("dashboards") or {}).get("path", "").strip("/")
    migrations_dir = (cfg.get("migrations") or "").strip("/")
    compose_checks = set(cfg.get("compose_checks") or [])
    images = cfg.get("images") or []
    binary_images = {b["image"] for b in (cfg.get("binaries") or [])}

    flags = {
        "all": False,
        "doc_only": False,
        "rust": False,
        "frontend": False,
        "python": False,
        "android": False,
        "terraform": False,
        "k3s": False,
        "vendor": False,
        "nix": False,
        "architecture": False,
        "images": False,
        "dashboards": False,
        "migrations": False,
    }

    for p in non_doc:
        matched_any = False

        if dashboards_path and under_dir(p, dashboards_path):
            flags["dashboards"] = True
            matched_any = True

        if migrations_dir and under_dir(p, migrations_dir):
            flags["migrations"] = True
            if "rust" in stack:
                flags["rust"] = True
            matched_any = True
        elif under_dir(p, "db/migrations"):
            flags["migrations"] = True
            if "rust" in stack:
                flags["rust"] = True
            matched_any = True

        is_k3s = cfg.get("nas_k3s") and (
            under_dir(p, k3s_dir)
            or under_dir(p, "dashboards")
            or under_dir(p, "config")
        )
        if is_k3s:
            flags["k3s"] = True
            matched_any = True

        is_tf = "terraform" in stack and (
            under_dir(p, "infrastructure/terraform")
            or (under_dir(p, "infrastructure") and not under_dir(p, k3s_dir))
        )
        if is_tf:
            flags["terraform"] = True
            matched_any = True

        is_android = "android" in stack and (
            under_dir(p, android_dir) or under_dir(p, "fdroid")
        )
        if is_android:
            flags["android"] = True
            matched_any = True

        is_frontend = "typescript" in stack and (
            under_dir(p, ts_dir)
            or (browser_dir and under_dir(p, browser_dir))
            or p in {"package.json", "pnpm-lock.yaml", "pnpm-workspace.yaml", "tsconfig.json"}
        )
        if is_frontend:
            flags["frontend"] = True
            matched_any = True

        is_python = "python" in stack and (
            (python_dir != "." and under_dir(p, python_dir))
            or (
                python_dir == "."
                and (
                    p.endswith(".py")
                    or p in {"pyproject.toml", "uv.lock", "poetry.lock", "requirements.txt"}
                    or under_dir(p, "src")
                    or under_dir(p, "tests")
                )
            )
            or p == "scripts/build-lambda.sh"
        )
        if is_python:
            flags["python"] = True
            matched_any = True

        is_image_file = any(under_dir(p, img) for img in images)
        if is_image_file:
            flags["images"] = True
            matched_any = True

        is_vendor = "vendor" in stack and (
            p in compose_checks
            or under_dir(p, "config")
            or under_dir(p, "dashboards")
            or is_image_file
            or "compose" in Path(p).name.lower()
        )
        if is_vendor:
            flags["vendor"] = True
            matched_any = True

        is_rust = "rust" in stack and (
            p in {"Cargo.toml", "Cargo.lock", "rust-toolchain", "rust-toolchain.toml"}
            or under_dir(p, ".cargo")
            or any(under_dir(p, ri) for ri in (cfg.get("rust_inputs") or []))
            or (rust_dir != "." and under_dir(p, rust_dir))
            or (rust_shared and rust_shared != "." and under_dir(p, rust_shared))
            or any(under_dir(p, img) for img in binary_images)
            or (
                rust_dir == "."
                and not (
                    is_tf
                    or is_k3s
                    or is_android
                    or is_frontend
                    or (dashboards_path and under_dir(p, dashboards_path))
                )
            )
        )
        if is_rust:
            flags["rust"] = True
            matched_any = True

        is_nix = "nix" in stack and not (
            is_tf or (dashboards_path and under_dir(p, dashboards_path))
        )
        if is_nix:
            flags["nix"] = True
            matched_any = True

        if p == "tecton.toml":
            flags["architecture"] = True
            matched_any = True

        # Conservative safety net: any unrecognized non-doc file fails open
        # so we never silently skip a check for a shared root file.
        if not matched_any:
            return {"all": True, "doc_only": False}

    if any(
        flags[k]
        for k in ("rust", "frontend", "python", "android", "terraform", "k3s", "vendor", "nix")
    ):
        flags["architecture"] = True

    return flags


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
    release_branch = env.get("RELEASE_BRANCH", "").strip()
    diff_available = env.get("DIFF_AVAILABLE", "false") == "true"
    changed_files = [
        line.strip()
        for line in env.get("CHANGED_FILES", "").splitlines()
        if line.strip()
    ]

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

    has_py_lambda = Path("scripts/build-lambda.sh").is_file()
    if (
        release
        and "python" in stack
        and not has_py_lambda
        and not cfg["lambdas"]
    ):
        raise ValueError("Missing scripts/build-lambda.sh for Python deployment")

    hook = "rust" in stack and bool(env.get("RUST_EXTRA_CI_COMMANDS"))

    if diff_available:
        changes = classify_changes(cfg, changed_files)
    else:
        changes = {"all": True, "doc_only": False}

    run_all = changes.get("all", False)
    doc_only = changes.get("doc_only", False)

    def want(key):
        return run_all or bool(changes.get(key, False))

    want_rust = "rust" in stack and want("rust")
    want_frontend = "typescript" in stack and (want("frontend") or (hook and want_rust))
    want_python = "python" in stack and want("python")
    want_android = "android" in stack and want("android")
    want_terraform = "terraform" in stack and want("terraform")
    want_k3s = bool(cfg["nas_k3s"]) and want("k3s")
    want_vendor = "vendor" in stack and want("vendor")
    want_nix = "nix" in stack and want("nix")
    want_arch = Path("tecton.toml").is_file() and want("architecture")

    # Determine which deploy steps are needed on main.
    has_images_cfg = (cfg["nas_k3s"] and cfg["nas_k3s_images"]) or bool(cfg["images"])
    deploy_steps = {
        "fdroid": bool(cfg.get("fdroid")) and want_android,
        "migrations": bool(cfg.get("migrations"))
        and (run_all or changes.get("migrations", False) or want_rust or want_terraform),
        "terraform": "terraform" in stack
        and (
            want_terraform
            or (want_rust and bool(cfg["lambdas"]))
            or (want_python and has_py_lambda)
            or (want_frontend and not cfg["images"])
        ),
        "images": has_images_cfg
        and (
            run_all
            or changes.get("images", False)
            or (want_rust and bool(cfg["binaries"]))
            or (want_frontend and "frontend" in cfg["images"])
            or (want_python and "backend" in cfg["images"])
            or (want_k3s and cfg["nas_k3s_images"])
        ),
        "k3s": bool(cfg["nas_k3s"]) and (want_k3s or run_all),
        "dashboards": bool(cfg["dashboards"].get("path"))
        and (run_all or changes.get("dashboards", False)),
        "release_branch": bool(release_branch)
        and (run_all or want_nix or want_rust),
    }
    if deploy_steps["images"] and cfg["nas_k3s"]:
        deploy_steps["k3s"] = True
    # deploy-k3s passes image-tag = github.sha, so whenever K3s deploys for an
    # image-producing repo, publish-images must run so that tag exists in GHCR.
    if deploy_steps["k3s"] and has_images_cfg:
        deploy_steps["images"] = True

    if doc_only:
        deploy_steps = {k: False for k in deploy_steps}

    # On main, ensure deploy-required build products are always produced when
    # their consuming deploy step is active (e.g. lambda binaries for TF apply,
    # or explicit deploy_artifacts verified by Restore deploy artifacts).
    deploy_any = any(deploy_steps.values())
    need_linux_product = release and bool(cfg["linux_files"]) and (
        want_rust
        or (deploy_steps["terraform"] and bool(cfg["lambdas"]))
        or (deploy_steps["images"] and bool(cfg["binaries"]))
        or (deploy_any and bool(set(cfg["deploy_files"]) & set(cfg["linux_files"])))
    )
    need_frontend_product = release and "typescript" in stack and (
        want_frontend
        or (deploy_steps["terraform"] and not cfg["images"])
        or (deploy_steps["images"] and "frontend" in cfg["images"])
        or (
            deploy_any
            and any(under_dir(f, cfg["typescript_dir"]) for f in cfg["deploy_files"])
        )
    )
    need_python_product = release and "python" in stack and has_py_lambda and (
        want_python or deploy_steps["terraform"]
    )
    need_android_product = release and "android" in stack and bool(cfg.get("fdroid")) and (
        want_android or deploy_steps["fdroid"]
    )

    jobs = []
    products = []

    def add(task, *, engine="", product=False, rust=""):
        publish = release and product
        jobs.append(dict(task=task, engine=engine, publish=publish, rust=rust))
        if publish:
            products.append(task)

    if want_rust:
        add("rust-lint", rust="lint")
        add("rust-coverage", rust="coverage")
    if need_linux_product:
        add("linux", rust="linux", product=True)

    # Existing hooks can generate files used by type checking, bundling or
    # deployment. Run them once in that consumer's workspace.
    if want_frontend or need_frontend_product:
        add("frontend", product=True, rust="extra" if hook else "")
    elif hook and want_rust:
        add("extra", rust="extra", product=bool(cfg["extra_files"]))

    if want_frontend:
        for engine in browser["engines"]:
            add(f"browser-{engine}", engine=engine)

    if want_python or need_python_product:
        add("python", product=has_py_lambda)
    if want_android or need_android_product:
        add("android", product=bool(cfg.get("fdroid")))
    if want_nix:
        add("nix")
    if want_terraform or (release and deploy_steps["terraform"]):
        add("terraform")
    if want_vendor:
        add("vendor")
    if want_k3s or (release and deploy_steps["k3s"]):
        add("k3s")
    if want_arch:
        add("architecture")

    if not jobs and not doc_only:
        raise ValueError("No CI tasks selected")

    deploy_needed = release and (
        not diff_available or any(deploy_steps.values())
    )

    return {
        "config": cfg,
        "matrix": {"include": jobs},
        "products": products,
        "has_jobs": bool(jobs),
        "deploy_needed": deploy_needed,
        "deploy_steps": deploy_steps,
    }


if __name__ == "__main__":
    result = plan(yaml.safe_load(Path("platform.yml").read_text()), os.environ)
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        for key in ("config", "matrix", "products", "deploy_steps"):
            print(
                f"{key}={json.dumps(result[key], separators=(',', ':'))}",
                file=output,
            )
        print(f"has_jobs={'true' if result['has_jobs'] else 'false'}", file=output)
        print(
            f"deploy_needed={'true' if result['deploy_needed'] else 'false'}",
            file=output,
        )
    print(json.dumps(result["matrix"], indent=2))
    print("deploy_steps:", json.dumps(result["deploy_steps"], indent=2))
