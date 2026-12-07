import os
import shutil
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts" / "install_skills.ps1"
SHELL = shutil.which("powershell") or shutil.which("pwsh")
SKILLS = ("pumba-projectsetup", "pumba-projectsetup-ai", "pumba-update-readme")
MARKER = "<!-- managed-by: projectsetup/scripts/install_skills.sh -->"
USAGE = r"Usage: powershell -ExecutionPolicy Bypass -File scripts\install_skills.ps1 [-DryRun] [-Uninstall]"

pytestmark = pytest.mark.skipif(SHELL is None, reason="PowerShell is not available")


def run_installer(
    home: Path, *args: str, script: Path = SCRIPT
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["USERPROFILE"] = str(home)
    return subprocess.run(
        [str(SHELL), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), *args],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def lines(text: str) -> list[str]:
    return text.splitlines()


def report_line(label: str, message: str) -> str:
    return f"{label:<12}{message}"


def skills_dir(home: Path) -> Path:
    return home / ".claude" / "skills"


def skill_dir(home: Path, skill: str) -> Path:
    return skills_dir(home) / skill


def skill_file(home: Path, skill: str) -> Path:
    return skill_dir(home, skill) / "SKILL.md"


def rendered_template(skill: str) -> bytes:
    template = (REPO / ".agents" / "global-skills" / skill / "SKILL.md").read_bytes()
    return template.replace(b"{{PROJECTSETUP_DIR}}", REPO.as_posix().encode("utf-8"))


def snapshot(root: Path) -> dict[str, bytes | None]:
    # The PowerShell host rewrites its own per-user data under AppData on every start.
    # The installer never touches AppData, so that host-owned folder is excluded.
    state: dict[str, bytes | None] = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if relative.parts[0] == "AppData":
            continue
        state[relative.as_posix()] = path.read_bytes() if path.is_file() else None
    return state


def install_claude(home: Path) -> None:
    (home / ".claude").mkdir(parents=True, exist_ok=True)
    result = run_installer(home)
    assert result.returncode == 0, result.stderr


def test_ps1_install_renders_all_skills(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)

    result = run_installer(home)

    assert result.returncode == 0
    assert result.stderr == ""
    stdout_lines = lines(result.stdout)
    for skill in SKILLS:
        assert skill_file(home, skill).read_bytes() == rendered_template(skill)
        target = str(skill_dir(home, skill))
        assert report_line("installed", f"claude/{skill}: {target}") in stdout_lines
    assert stdout_lines[-1] == f"Source: {REPO.as_posix()}"


def test_ps1_rerun_reports_unchanged(tmp_path: Path) -> None:
    home = tmp_path / "home"
    install_claude(home)
    before = {skill: skill_file(home, skill).read_bytes() for skill in SKILLS}

    result = run_installer(home)

    assert result.returncode == 0
    stdout_lines = lines(result.stdout)
    for skill in SKILLS:
        target = str(skill_dir(home, skill))
        assert report_line("unchanged", f"claude/{skill}: {target}") in stdout_lines
        assert skill_file(home, skill).read_bytes() == before[skill]


def test_ps1_modified_managed_skill_is_updated(tmp_path: Path) -> None:
    home = tmp_path / "home"
    install_claude(home)
    changed = "pumba-projectsetup-ai"
    skill_file(home, changed).write_bytes(f"{MARKER}\nold content\n".encode("utf-8"))

    result = run_installer(home)

    assert result.returncode == 0
    stdout_lines = lines(result.stdout)
    target = str(skill_dir(home, changed))
    assert report_line("updated", f"claude/{changed}: {target}") in stdout_lines
    assert skill_file(home, changed).read_bytes() == rendered_template(changed)
    for other in SKILLS:
        if other != changed:
            other_target = str(skill_dir(home, other))
            assert report_line("unchanged", f"claude/{other}: {other_target}") in stdout_lines


def test_ps1_missing_agent_folder_is_skipped(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)

    result = run_installer(home)

    assert result.returncode == 0
    stdout_lines = lines(result.stdout)
    assert report_line("skipped", "codex: not installed") in stdout_lines
    assert report_line("skipped", "opencode: not installed") in stdout_lines
    assert report_line("skipped", "antigravity: not installed") in stdout_lines
    assert not (home / ".codex").exists()
    assert not (home / ".config").exists()
    assert not (home / ".gemini").exists()


def test_ps1_unmanaged_skill_folder_is_conflict(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    unmanaged_dir = skill_dir(home, "pumba-projectsetup-ai")
    unmanaged_dir.mkdir(parents=True)
    (unmanaged_dir / "SKILL.md").write_bytes(b"user content\n")

    result = run_installer(home)

    assert result.returncode == 1
    assert report_line(
        "conflict",
        f"claude/pumba-projectsetup-ai: {unmanaged_dir} exists and was not created by this installer",
    ) in lines(result.stderr)
    assert (unmanaged_dir / "SKILL.md").read_bytes() == b"user content\n"
    for skill in ("pumba-projectsetup", "pumba-update-readme"):
        assert skill_file(home, skill).read_bytes() == rendered_template(skill)


def test_ps1_missing_template_writes_nothing(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    script_copy = repo / "scripts" / "install_skills.ps1"
    script_copy.parent.mkdir(parents=True)
    shutil.copyfile(SCRIPT, script_copy)
    for skill in ("pumba-projectsetup", "pumba-projectsetup-ai"):
        source = REPO / ".agents" / "global-skills" / skill / "SKILL.md"
        destination = repo / ".agents" / "global-skills" / skill / "SKILL.md"
        destination.parent.mkdir(parents=True)
        shutil.copyfile(source, destination)
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    before = snapshot(home)

    result = run_installer(home, script=script_copy)

    assert result.returncode != 0
    assert "Error: Missing template:" in result.stderr
    assert "pumba-update-readme" in result.stderr
    assert snapshot(home) == before


def test_ps1_uninstall_removes_managed_skills(tmp_path: Path) -> None:
    home = tmp_path / "home"
    install_claude(home)

    result = run_installer(home, "-Uninstall")

    assert result.returncode == 0
    stdout_lines = lines(result.stdout)
    for skill in SKILLS:
        assert not skill_dir(home, skill).exists()
        target = str(skill_dir(home, skill))
        assert report_line("removed", f"claude/{skill}: {target}") in stdout_lines


def test_ps1_uninstall_keeps_folder_with_other_files(tmp_path: Path) -> None:
    home = tmp_path / "home"
    install_claude(home)
    kept_dir = skill_dir(home, "pumba-projectsetup")
    (kept_dir / "notes.txt").write_bytes(b"keep me\n")

    result = run_installer(home, "-Uninstall")

    assert result.returncode == 0
    assert not (kept_dir / "SKILL.md").exists()
    assert (kept_dir / "notes.txt").read_bytes() == b"keep me\n"
    assert report_line(
        "warning",
        f"claude/pumba-projectsetup: {kept_dir} kept, it contains other files",
    ) in lines(result.stderr)
    for skill in ("pumba-projectsetup-ai", "pumba-update-readme"):
        assert not skill_dir(home, skill).exists()


def test_ps1_uninstall_reports_absent_when_nothing_installed(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)

    result = run_installer(home, "-Uninstall")

    assert result.returncode == 0
    stdout_lines = lines(result.stdout)
    for skill in SKILLS:
        target = str(skill_dir(home, skill))
        assert report_line("absent", f"claude/{skill}: {target}") in stdout_lines
    assert not skills_dir(home).exists()


def assert_every_report_is_dry_run(result: subprocess.CompletedProcess[str]) -> None:
    stdout_reports = [line for line in lines(result.stdout) if not line.startswith("Source: ")]
    assert stdout_reports
    for line in stdout_reports + lines(result.stderr):
        if line.strip():
            assert line.startswith("[dry-run] ")


def test_ps1_dry_run_changes_nothing(tmp_path: Path) -> None:
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    before = snapshot(home)

    result = run_installer(home, "-DryRun")

    assert result.returncode == 0
    assert snapshot(home) == before
    assert_every_report_is_dry_run(result)

    install_claude(home)
    before = snapshot(home)

    result = run_installer(home, "-DryRun", "-Uninstall")

    assert result.returncode == 0
    assert snapshot(home) == before
    assert_every_report_is_dry_run(result)


@pytest.mark.parametrize("option", ["-Help", "-h"])
def test_ps1_help_prints_usage_and_exits_zero(tmp_path: Path, option: str) -> None:
    result = run_installer(tmp_path, option)

    assert result.returncode == 0
    assert USAGE in lines(result.stdout)


def test_ps1_unknown_option_exits_two(tmp_path: Path) -> None:
    result = run_installer(tmp_path, "--bogus")

    assert result.returncode == 2
    stderr_lines = lines(result.stderr)
    assert "Error: unknown option: --bogus" in stderr_lines
    assert USAGE in stderr_lines
