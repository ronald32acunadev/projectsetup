from pathlib import Path

import pytest

import test_install_skills as shell
import test_install_skills_ps1 as powershell

MODES = {
    "pumba-projectsetup": "pumba-local-first",
    "pumba-projectsetup-ai": "pumba-hosted-only",
}
MANAGED = powershell.MARKER + "\n"


@pytest.fixture(params=["shell", "powershell"])
def installer(request):
    if request.param == "powershell":
        if not powershell.SHELL:
            pytest.skip("PowerShell is not available")
        return powershell.run_installer, "-DryRun", "-Uninstall"
    return shell.run_installer, "--dry-run", "--uninstall"


def write_skill(root: Path, name: str, text: str) -> Path:
    folder = root / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(text, encoding="utf-8")
    return folder


def test_mode_lifecycle(tmp_path: Path, installer) -> None:
    run, dry, uninstall = installer
    root = powershell.skills_dir(tmp_path)
    for old in MODES:
        write_skill(root, old, MANAGED)
    before = powershell.snapshot(root)
    preview = run(tmp_path, dry)
    assert preview.returncode == 0 and preview.stderr == ""
    assert powershell.snapshot(root) == before
    for old, new in MODES.items():
        assert f"removed     claude/{old}:" in preview.stdout
        assert f"installed   claude/{new}:" in preview.stdout

    result = run(tmp_path)
    assert result.returncode == 0 and result.stderr == ""
    for old, new in MODES.items():
        assert not (root / old).exists()
        assert (root / new / "SKILL.md").is_file()
    installed = powershell.snapshot(root)
    repeat = run(tmp_path)
    assert repeat.returncode == 0 and repeat.stderr == ""
    assert powershell.snapshot(root) == installed

    for old in MODES:
        write_skill(root, old, MANAGED)
    keep = root / "pumba-projectsetup" / "notes.txt"
    keep.write_bytes(b"mine")
    before = powershell.snapshot(root)
    preview = run(tmp_path, dry, uninstall)
    assert preview.returncode == 0 and powershell.snapshot(root) == before
    result = run(tmp_path, uninstall)
    assert result.returncode == 0 and "warning" in result.stderr
    assert keep.read_bytes() == b"mine"
    for name in (*MODES, *MODES.values()):
        assert f"removed     claude/{name}:" in result.stdout
        assert not (root / name / "SKILL.md").exists()


def test_legacy_mode_conflict(tmp_path: Path, installer) -> None:
    run, _, _ = installer
    root = powershell.skills_dir(tmp_path)
    write_skill(root, "pumba-projectsetup", MANAGED)
    write_skill(root, "pumba-local-first", "mine")
    write_skill(root, "pumba-projectsetup-ai", "custom")
    before = powershell.snapshot(root)
    result = run(tmp_path)
    assert result.returncode == 1
    for name in ("pumba-local-first", "pumba-projectsetup-ai"):
        assert f"conflict    claude/{name}:" in result.stderr
    after = powershell.snapshot(root)
    assert before.items() <= after.items()


def test_failed_replacement_preserves_legacy(tmp_path: Path, installer) -> None:
    run, _, _ = installer
    root = powershell.skills_dir(tmp_path)
    legacy = write_skill(root, "pumba-projectsetup", MANAGED)
    replacement = write_skill(root, "pumba-local-first", MANAGED)
    obstruction = replacement / "SKILL.md.tmp"
    obstruction.mkdir()
    (obstruction / "notes").write_bytes(b"user file")
    before = (legacy / "SKILL.md").read_bytes()

    result = run(tmp_path)

    assert result.returncode != 0
    assert (legacy / "SKILL.md").read_bytes() == before
    assert (obstruction / "notes").read_bytes() == b"user file"
