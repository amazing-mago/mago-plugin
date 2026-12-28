"""Holds the manifests to one another: one name, version, description and server address.

Run: python3 tools/check.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://mcp.mago.co/mcp"
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


plugin = load("plugin.json")
for path in (".claude-plugin/plugin.json", "gemini-extension.json"):
    other = load(path)
    for key in ("name", "version", "description"):
        check(other[key] == plugin[key], f"{path}: {key} differs from plugin.json")
listed = load(".claude-plugin/marketplace.json")["plugins"][0]
check(listed["name"] == plugin["name"], "marketplace.json: name differs from plugin.json")
check(listed["description"] == plugin["description"], "marketplace.json: description differs from plugin.json")

for path, key in (("mcp.json", "url"), (".mcp.json", "url"), ("gemini-extension.json", "httpUrl")):
    check(load(path)["mcpServers"]["mago"][key] == URL, f"{path}: not {URL}")

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
check(bool(skills), "no skills")
for skill in skills:
    text = skill.read_text(encoding="utf-8")
    head = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    check(head is not None, f"{skill.parent.name}: front matter is not name then description")
    if head:
        check(head[1] == skill.parent.name, f"{skill.parent.name}: name differs from its folder")
        check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", head[1]) is not None and len(head[1]) <= 64, f"{head[1]}: bad name")
        check(len(head[2]) <= 1024, f"{head[1]}: description over 1024 characters")

for path in ROOT.rglob("*"):
    if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".json", ".py"}:
        check(re.search(r"mago_pat_[A-Za-z0-9]", path.read_text(encoding="utf-8")) is None, f"{path.name}: holds a token")

print("\n".join(errors) or f"ok: {plugin['name']} {plugin['version']}, {len(skills)} skills")
sys.exit(bool(errors))
