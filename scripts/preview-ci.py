"""Show the shared workflow's selected jobs without running caller commands."""

import argparse
import json
import os
from pathlib import Path
import sys

import yaml


ACTIONS = Path(__file__).resolve().parents[1] / ".github/actions"
sys.path[:0] = [str(ACTIONS / name) for name in ("ci-plan", "browser-config")]

from config import detect  # noqa: E402
from plan import plan  # noqa: E402


def preview(repo, main):
    os.chdir(repo)
    workflow = yaml.safe_load(Path(".github/workflows/ci.yml").read_text())
    callers = [
        job
        for job in workflow["jobs"].values()
        if "ahara/.github/workflows/ci.yml@" in job.get("uses", "")
    ]
    if len(callers) != 1:
        raise ValueError(f"Expected one shared CI caller in {repo}")
    inputs = callers[0].get("with", {})
    if any("${{" in str(value) for value in inputs.values()):
        raise ValueError("Preview requires literal workflow inputs")
    env = {key.upper(): value for key, value in inputs.items()}
    env["BUILD_RELEASE"] = str(main and inputs.get("deploy", True)).lower()
    env["BROWSER_CONFIG"] = json.dumps(detect(Path.cwd()))
    return plan(yaml.safe_load(Path("platform.yml").read_text()), env)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repos", nargs="+", type=Path)
    parser.add_argument(
        "--main", action="store_true", help="include main-branch products"
    )
    args = parser.parse_args()
    for repo in [p.resolve() for p in args.repos]:
        result = preview(repo, args.main)
        jobs = [
            j["task"] + (" (with Rust hook)" if j["rust"] == "extra" else "")
            for j in result["matrix"]["include"]
        ]
        print(repo.name)
        print("  Required jobs  ", ", ".join(jobs))
        print("  Archives       ", ", ".join(result["products"]) or "none")
