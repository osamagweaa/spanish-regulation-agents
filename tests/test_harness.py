#!/usr/bin/env python3
"""Checks that the harness hangs together. No network. Run: python3 tests/test_harness.py"""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AGENTS = ["labour", "housing", "tax", "procedures", "aids", "verifier"]


def read(*parts):
    return open(os.path.join(ROOT, *parts), encoding="utf-8").read()


def md_files():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        out += [os.path.join(base, f) for f in files if f.endswith(".md")]
    return out


def test_every_specialist_exists_with_front_matter():
    for a in AGENTS:
        text = read(".claude", "agents", f"{a}.md")
        assert text.startswith("---\n"), a
        head = text.split("---\n")[1]
        assert f"name: {a}\n" in head, a
        assert "description: " in head, a


def test_coordinator_names_every_specialist():
    text = read("CLAUDE.md")
    for a in AGENTS:
        assert f".claude/agents/{a}.md" in text, a


def test_every_path_mentioned_in_docs_exists():
    pattern = re.compile(r"`((?:\.claude|harness|cases|reference|tools|tests|skills)/[\w./-]+)`")
    missing = []
    for path in md_files():
        for ref in pattern.findall(open(path, encoding="utf-8").read()):
            if not os.path.exists(os.path.join(ROOT, ref)):
                missing.append(f"{os.path.relpath(path, ROOT)} -> {ref}")
    assert not missing, missing


def test_cases_listed_in_the_index_exist_and_have_the_headings():
    listed = re.findall(r"\| `([\w-]+\.md)` \|", read("cases", "README.md"))
    assert len(listed) >= 5
    on_disk = sorted(f for f in os.listdir(os.path.join(ROOT, "cases")) if f != "README.md")
    assert sorted(listed) == on_disk
    for f in listed:
        text = read("cases", f)
        for heading in ("**Specialists:**", "## Clocks already running", "## Ask", "## Order of work", "## Human help"):
            assert heading in text, f"{f}: {heading}"


def test_law_index_rows_are_well_formed():
    rows = [r for r in read("reference", "LAW-INDEX.md").splitlines() if re.match(r"\| .* \| BOE-A-", r)]
    assert len(rows) >= 10
    for r in rows:
        cells = [c.strip() for c in r.strip("|").split("|")]
        assert re.fullmatch(r"BOE-A-\d{4}-\d+", cells[2]), r
        assert re.fullmatch(r"\d+", cells[3]), r
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}|read \d{4}-\d{2}-\d{2}", cells[4]), r


def test_boe_ids_used_by_agents_and_cases_are_in_the_index():
    index = read("reference", "LAW-INDEX.md")
    for path in md_files():
        rel = os.path.relpath(path, ROOT)
        if not rel.startswith((".claude", "cases")):
            continue
        for boe in re.findall(r"BOE-A-\d{4}-\d+", open(path, encoding="utf-8").read()):
            assert boe in index, f"{rel}: {boe} not in LAW-INDEX.md"


def test_referral_is_disclosed_and_not_oversold():
    text = read("harness", "HUMAN-HELP.md")
    assert "run by the maker of this repository" in text
    assert "Free and official first" in text
    assert "Do not call a listed office recommended" in text


def test_connector_config_holds_no_secret():
    cfg = json.loads(read(".mcp.json"))
    server = cfg["mcpServers"]["dalilek"]
    assert server == {"type": "http", "url": "https://dalilek.net/mcp"}


def test_personal_state_files_are_ignored():
    ignore = read(".gitignore")
    for name in ("PROFILE.md", "watch-log.md", ".env"):
        assert name in ignore, name


def main():
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  pass  {name}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"  FAIL  {name}: {type(e).__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
