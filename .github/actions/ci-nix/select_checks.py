"""Select proportionate Nix fast checks and VM suites from ci/checks.json."""

import json
import os
from pathlib import Path
import re
import shlex
import sys


def glob_to_regex(pattern):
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


def select(manifest, changed_files, diff_available):
    fast = list(manifest.get("fast") or [])
    vm_entries = manifest.get("vm") or []
    global_globs = list(manifest.get("global_globs") or ["flake.nix", "flake.lock", "ci/**"])
    build_drivers = manifest.get("build_drivers", True)

    selected_vms = []
    reasons = {}

    if not diff_available:
        for entry in vm_entries:
            selected_vms.append(entry["attr"])
            reasons[entry["name"]] = "diff unavailable (fail-open: running all VM suites)"
    elif any(match_any(p, global_globs) for p in changed_files):
        for entry in vm_entries:
            selected_vms.append(entry["attr"])
            reasons[entry["name"]] = "global Nix/CI file changed"
    else:
        for entry in vm_entries:
            globs = entry.get("globs") or []
            matched = [p for p in changed_files if match_any(p, globs)]
            if matched:
                selected_vms.append(entry["attr"])
                reasons[entry["name"]] = f"matched {', '.join(matched[:3])}"
            else:
                reasons[entry["name"]] = "skipped (no matching files changed)"

    # Build the Python test driver for every selected VM in the fast gate so
    # testScript syntax/type errors short-circuit in seconds before QEMU boots.
    if build_drivers:
        for attr in selected_vms:
            driver_attr = f"{attr}.driver"
            if driver_attr not in fast:
                fast.append(driver_attr)

    return {
        "fast": fast,
        "vm": selected_vms,
        "reasons": reasons,
    }


def main():
    manifest_path = Path("ci/checks.json")
    if not manifest_path.is_file():
        print("LEGACY=true")
        return 0
    manifest = json.loads(manifest_path.read_text())
    diff_available = os.environ.get("DIFF_AVAILABLE", "false") == "true"
    changed_files = [
        line.strip()
        for line in os.environ.get("CHANGED_FILES", "").splitlines()
        if line.strip()
    ]
    res = select(manifest, changed_files, diff_available)
    for name, reason in res["reasons"].items():
        print(f"── nix VM suite '{name}': {reason}", file=sys.stderr)
    print("LEGACY=false")
    print("FAST_ATTRS=" + shlex.quote(" ".join(res["fast"])))
    print("VM_ATTRS=" + shlex.quote(" ".join(res["vm"])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
