import os
import stat
import subprocess
from pathlib import Path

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
