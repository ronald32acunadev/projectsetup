import os
import stat
import subprocess
from pathlib import Path

from test_skill_contracts import SKILLS

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "install_skills.sh"


def run_installer(home: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    return subprocess.run(
        ["sh", str(SCRIPT), *args],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def run_installer_direct(
    home: Path,
    *args: str,
    cwd: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    return subprocess.run(
        [str(SCRIPT), *args],
        env=env,
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


def test_install_writes_ai_skill_rendered(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()

    result = run_installer(tmp_path)

    assert result.returncode == 0
    installed = (tmp_path / ".claude/skills/pumba-projectsetup-ai/SKILL.md").read_text(
        encoding="utf-8"
    )
    expected = (
        (REPO / ".agents/global-skills/pumba-projectsetup-ai/SKILL.md")
        .read_text(encoding="utf-8")
        .replace("{{PROJECTSETUP_DIR}}", str(REPO))
    )
    assert installed == expected
    assert "{{PROJECTSETUP_DIR}}" not in installed


def test_install_keeps_existing_skills(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()

    result = run_installer(tmp_path)

    assert result.returncode == 0
    assert (tmp_path / ".claude/skills/pumba-projectsetup/SKILL.md").exists()
    assert (tmp_path / ".claude/skills/pumba-update-readme/SKILL.md").exists()


def test_uninstall_removes_ai_skill(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()
    run_installer(tmp_path)

    result = run_installer(tmp_path, "--uninstall")

    assert result.returncode == 0
    assert not (tmp_path / ".claude/skills/pumba-projectsetup-ai").exists()


def test_unmanaged_ai_skill_is_conflict(tmp_path: Path) -> None:
    skill_dir = tmp_path / ".claude/skills/pumba-projectsetup-ai"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("user content\n", encoding="utf-8")

    result = run_installer(tmp_path)

    assert result.returncode == 1
    assert "conflict" in result.stderr
    assert (skill_dir / "SKILL.md").read_text(encoding="utf-8") == "user content\n"


def test_script_has_owner_execute_bit() -> None:
    assert bool(SCRIPT.stat().st_mode & stat.S_IXUSR) is True


def test_direct_execution_dry_run(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()

    result = run_installer_direct(tmp_path, "--dry-run")

    assert result.returncode == 0
    assert "[dry-run] installed" in result.stdout
    assert not (tmp_path / ".claude/skills").exists()


def test_direct_execution_from_other_cwd_installs_skills(tmp_path: Path) -> None:
    home = tmp_path / "home"
    work_dir = tmp_path / "elsewhere"
    (home / ".claude").mkdir(parents=True)
    work_dir.mkdir()

    result = run_installer_direct(home, cwd=work_dir)

    assert result.returncode == 0
    installed = (home / ".claude/skills/pumba-projectsetup/SKILL.md").read_text(
        encoding="utf-8"
    )
    expected = (
        (REPO / ".agents/global-skills/pumba-projectsetup/SKILL.md")
        .read_text(encoding="utf-8")
        .replace("{{PROJECTSETUP_DIR}}", str(REPO))
    )
    assert installed == expected


def test_direct_execution_help_and_unknown_option_usage(tmp_path: Path) -> None:
    help_result = run_installer_direct(tmp_path, "--help")

    assert help_result.returncode == 0
    assert help_result.stdout == "Usage: ./scripts/install_skills.sh [--dry-run] [--uninstall]\n"

    bad_result = run_installer_direct(tmp_path, "--bogus")

    assert bad_result.returncode == 2
    assert "Error: unknown option: --bogus" in bad_result.stderr
    assert "Usage: ./scripts/install_skills.sh [--dry-run] [--uninstall]" in bad_result.stderr


def test_all_skills_install_and_repeat(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()
    first = run_installer(tmp_path)
    assert (first.returncode, first.stderr) == (0, "")
    for skill in SKILLS:
        target = tmp_path / ".claude/skills" / skill / "SKILL.md"
        source = REPO / ".agents/global-skills" / skill / "SKILL.md"
        assert target.read_bytes() == source.read_bytes().replace(
            b"{{PROJECTSETUP_DIR}}", str(REPO).encode()
        )
    second = run_installer(tmp_path)
    assert (second.returncode, second.stderr) == (0, "")
    for skill in SKILLS:
        assert f"unchanged   claude/{skill}:" in second.stdout
        target = tmp_path / ".claude/skills" / skill / "SKILL.md"
        source = REPO / ".agents/global-skills" / skill / "SKILL.md"
        assert target.read_bytes() == source.read_bytes().replace(
            b"{{PROJECTSETUP_DIR}}", str(REPO).encode()
        )


def test_managed_skill_lifecycle(tmp_path: Path) -> None:
    root = tmp_path / ".claude/skills"
    foreign = root / "pumba-review/SKILL.md"
    foreign.parent.mkdir(parents=True)
    foreign.write_bytes(b"mine")
    for args in [("--dry-run",), ()]:
        result = run_installer(tmp_path, *args)
        assert result.returncode == 1
        assert "conflict" in result.stderr and "pumba-review" in result.stderr
        assert foreign.read_bytes() == b"mine"
        if args:
            assert list(root.iterdir()) == [foreign.parent]
    extra = root / "pumba-doctor/notes"
    extra.write_bytes(b"keep")
    for args in [("--dry-run", "--uninstall"), ("--uninstall",)]:
        result = run_installer(tmp_path, *args)
        assert result.returncode == 1
        assert "conflict" in result.stderr
        assert extra.read_bytes() == b"keep" and foreign.read_bytes() == b"mine"
        for skill in SKILLS:
            if skill != "pumba-review":
                assert (root / skill / "SKILL.md").exists() == ("--dry-run" in args)
