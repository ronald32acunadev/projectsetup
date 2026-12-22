import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "pumba-local-first",
    "pumba-hosted-only",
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
        check_metadata(path, name)


def check_metadata(path: Path, name: str) -> None:
    assert path.is_file(), str(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines and lines[0] == "---" and "---" in lines[1:], str(path)
    header = lines[1:lines.index("---", 1)]
    try:
        metadata = yaml.safe_load("\n".join(header))
    except yaml.YAMLError as error:
        raise AssertionError(f"{path}: invalid YAML front matter") from error
    assert isinstance(metadata, dict), str(path)
    for key in ("name", "description"):
        assert sum(line.startswith(f"{key}:") for line in header) == 1, str(path)
    assert metadata.get("name") == name, str(path)
    description = metadata.get("description")
    assert isinstance(description, str), str(path)
    assert re.search(rf"/{re.escape(name)}(?![\w-])", description), str(path)


def test_invalid_description_escape(tmp_path: Path) -> None:
    path = tmp_path / "SKILL.md"
    path.write_text(
        '---\nname: pumba-git\ndescription: "Use /pumba-git for \\q"\n---\n',
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match=re.escape(str(path))):
        check_metadata(path, "pumba-git")


def test_parenthesized_command_requires_exact_name(tmp_path: Path) -> None:
    path = tmp_path / "SKILL.md"
    header = '---\nname: pumba-git\ndescription: "Use (/pumba-git) for commits"\n---\n'
    path.write_text(header, encoding="utf-8")
    check_metadata(path, "pumba-git")

    path.write_text(header.replace("/pumba-git", "/pumba-git-extra"), encoding="utf-8")
    with pytest.raises(AssertionError, match=re.escape(str(path))):
        check_metadata(path, "pumba-git")


def test_mode_contracts() -> None:
    templates = ROOT / ".agents/global-skills"
    local = (templates / "pumba-local-first/SKILL.md").read_text(encoding="utf-8")
    hosted = (templates / "pumba-hosted-only/SKILL.md").read_text(encoding="utf-8")
    assert "central local-first hierarchy" in local
    assert "Never call `pumbastudio`, `pumbalama`" in hosted
    assert "Never delegate tests" in hosted
    for path in ("README.md", "CLAUDE.md"):
        guide = (ROOT / path).read_text(encoding="utf-8")
        assert "pumba-local-first" in guide and "pumba-hosted-only" in guide
