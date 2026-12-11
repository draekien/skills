#!/usr/bin/env python3
# /// script
# dependencies = []
# ///
"""
Generic reader/writer for a single skill's section of .draekien/.skillsrc.

Copied verbatim into each consuming skill's scripts/ directory as skillsrc.py —
see specs/skillsrc.md for the convention this implements. Keep the copies in sync
with `uv run tests/check-shared-scripts.py --fix`.

Usage:
  uv run scripts/skillsrc.py --config <path> --skill <skill-name> get <key> [--default <value>]
  uv run scripts/skillsrc.py --config <path> --skill <skill-name> set <key> <value> [--json]

<key> is a key in the skill's block, or a dotted path to a nested key: pr.draft
reads and writes {"<skill-name>": {"pr": {"draft": ...}}}.

get  — prints the key's value, or --default (or "" if omitted) if absent;
       a string prints as-is, any other value prints as JSON
set  — merges the key into the file, preserving all other keys; the value is
       stored as a string, or parsed as JSON with --json (true, 4, "x", {...})

Exit codes:
  0  success
  2  usage error
  3  config file unreadable or not valid JSON
"""

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def load(config_path: Path) -> dict:
    if not config_path.exists():
        return {}
    try:
        return json.loads(config_path.read_text(encoding="utf-8"))
    except OSError as e:
        print(f"error: could not read {config_path}: {e}", file=sys.stderr)
        sys.exit(3)
    except json.JSONDecodeError:
        print(
            f"error: {config_path} is not valid JSON — fix or delete it",
            file=sys.stderr,
        )
        sys.exit(3)


def cmd_get(config_path: Path, skill: str, key: str, default: str) -> int:
    node = load(config_path).get(skill, {})
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            print(default)
            return 0
        node = node[part]
    print(node if isinstance(node, str) else json.dumps(node))
    return 0


def cmd_set(config_path: Path, skill: str, key: str, value: str, as_json: bool) -> int:
    if as_json:
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            print(f"error: --json value is not valid JSON: {value}", file=sys.stderr)
            return 2
    else:
        parsed = value
    data = load(config_path)
    *parents, leaf = key.split(".")
    node = data.setdefault(skill, {})
    for i, part in enumerate(parents):
        node = node.setdefault(part, {})
        if not isinstance(node, dict):
            path = ".".join(parents[: i + 1])
            print(f"error: {path} holds a value, not an object", file=sys.stderr)
            return 2
    node[leaf] = parsed
    config_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage a skill's config in .skillsrc")
    parser.add_argument("--config", required=True, help="Path to .draekien/.skillsrc")
    parser.add_argument("--skill", required=True, help="Skill name (top-level key)")
    subparsers = parser.add_subparsers(dest="command")

    get_p = subparsers.add_parser("get", help="Print a config value")
    get_p.add_argument("key", help="Config key, or dotted path to a nested key")
    get_p.add_argument("--default", default="", help="Value to print if the key is absent")

    set_p = subparsers.add_parser("set", help="Set a config value")
    set_p.add_argument("key", help="Config key, or dotted path to a nested key")
    set_p.add_argument("value", help="New value for the key")
    set_p.add_argument("--json", action="store_true", help="Parse the value as JSON")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 2

    config_path = Path(args.config)

    if args.command == "get":
        return cmd_get(config_path, args.skill, args.key, args.default)
    if args.command == "set":
        return cmd_set(config_path, args.skill, args.key, args.value, args.json)

    return 2


if __name__ == "__main__":
    sys.exit(main())
