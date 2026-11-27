"""What CI checks about the plugin itself: the manifests agree, and every skill has a
SKILL.md whose name is its folder's name and that points at no path outside the plugin."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []

plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
if [p["name"] for p in market["plugins"]] != [plugin["name"]]:
    problems.append("marketplace.json must list exactly the plugin named in plugin.json")
if not re.fullmatch(r"\d+\.\d+\.\d+", plugin.get("version", "")):
    problems.append("plugin.json: version must be MAJOR.MINOR.PATCH")
elif f"## [{plugin['version']}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
    problems.append(f"CHANGELOG.md has no section for {plugin['version']}")

# The same plugin is packaged for other agents; every manifest carries the same name and version.
for other in (".codex-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"):
    manifest = json.loads((ROOT / other).read_text(encoding="utf-8"))
    if (manifest.get("name"), manifest.get("version")) != (plugin["name"], plugin.get("version")):
        problems.append(f"{other}: name and version must match .claude-plugin/plugin.json")
codex_market = json.loads((ROOT / ".agents" / "plugins" / "marketplace.json").read_text(encoding="utf-8"))
if [p["name"] for p in codex_market["plugins"]] != [plugin["name"]]:
    problems.append(".agents/plugins/marketplace.json must list exactly the plugin")

skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
if not skills:
    problems.append("no skills")
for skill in skills:
    path = skill / "SKILL.md"
    if not path.is_file():
        problems.append(f"{skill.name}: no SKILL.md")
        continue
    text = path.read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    name = re.search(r"^name: (.+)$", front[1], re.M) if front else None
    if not name or name[1].strip() != skill.name:
        problems.append(f"{skill.name}: frontmatter name must be {skill.name!r}")
    if not front or not re.search(r"^description: \S", front[1], re.M):
        problems.append(f"{skill.name}: no description")
    for file in skill.rglob("*.md"):
        # CLAUDE_ variables are filled in by Claude Code only; other agents would see them as text.
        for bad in (".claude/skills", "tools/review", "tools/htr", "${CLAUDE_"):
            if bad in file.read_text(encoding="utf-8"):
                problems.append(f"{file.relative_to(ROOT)}: {bad} does not work in every agent that loads the plugin")

print("\n".join(problems) or f"plugin {plugin['name']} {plugin['version']}: {len(skills)} skills OK")
sys.exit(1 if problems else 0)
