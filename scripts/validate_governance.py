#!/usr/bin/env python3
"""Dependency-free validation for CEF governance JSON artefacts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY_PATH = ROOT / "governance" / "runner-policy.json"
RULESET_PATH = ROOT / "governance" / "github" / "branch-protection-ruleset.json"


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"{path.relative_to(ROOT)}: invalid JSON: {exc}") from exc


def main() -> int:
    json_files = sorted(
        p for p in ROOT.rglob("*.json")
        if ".git" not in p.parts and "node_modules" not in p.parts
    )
    errors: list[str] = []
    for path in json_files:
        try:
            load_json(path)
        except ValueError as exc:
            errors.append(str(exc))

    if POLICY_PATH.exists():
        policy = load_json(POLICY_PATH)
        if policy.get("policy_id") != "CEF-RUNNER-001":
            errors.append("runner policy: unexpected policy_id")
        defaults = policy.get("defaults", {})
        if not defaults.get("concurrency_group"):
            errors.append("runner policy: concurrency_group is required")
        if defaults.get("max_parallel", 0) < 1:
            errors.append("runner policy: max_parallel must be >= 1")
        if not 1 <= defaults.get("timeout_minutes", 0) <= 360:
            errors.append("runner policy: timeout_minutes must be 1..360")
        ids = [r.get("id") for r in policy.get("rules", [])]
        if len(ids) != len(set(ids)):
            errors.append("runner policy: duplicate rule IDs")

    if RULESET_PATH.exists():
        ruleset = load_json(RULESET_PATH)
        if ruleset.get("enforcement") != "active":
            errors.append("ruleset template: expected intended enforcement active")
        if not ruleset.get("rules"):
            errors.append("ruleset template: no rules defined")
        if ruleset.get("bypass_actors") != []:
            errors.append("ruleset template: bypass_actors must remain empty by default")
        if not ruleset.get("_cef_note"):
            errors.append("ruleset template: activation warning is required")

    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors))
        return 1
    print(f"Validated {len(json_files)} JSON documents and CEF governance policy.")
    print("Note: this validates repository artefacts, not GitHub-side ruleset activation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
