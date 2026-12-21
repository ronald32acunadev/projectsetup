import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "pumba-projectsetup",
    "pumba-projectsetup-ai",
    "pumba-update-readme",
    "pumba-doctor",
    "pumba-git",
    "pumba-review",
    "pumba-release",
)


def test_rules_mirror() -> None:
    mirror = ROOT / ".agents/rules/AGENTS.md"
    assert mirror.read_bytes() == (ROOT / "AGENTS.md").read_bytes(), str(mirror)


def test_skill_metadata() -> None:
    for name in SKILLS:
        path = ROOT / ".agents/global-skills" / name / "SKILL.md"
        assert path.is_file(), str(path)
        lines = path.read_text(encoding="utf-8").splitlines()
        assert lines and lines[0] == "---" and "---" in lines[1:], str(path)
        header = lines[1:lines.index("---", 1)]
        names = [line for line in header if line.startswith("name:")]
        assert names == [f"name: {name}"], str(path)
        triggers = [line for line in header if line.startswith("description:")]
        assert len(triggers) == 1, str(path)
        assert re.fullmatch(r'description: "[^"]*' + f'/{name}' + r'(?![\w-])[^"]+"', triggers[0]), str(path)
