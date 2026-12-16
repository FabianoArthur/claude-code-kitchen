"""The private-data check must fail, not skip, when the list is required and missing."""
import os
import subprocess
import sys
from pathlib import Path

import test_no_private_data as check


def run(tmp_path, **env):
    tests = tmp_path / "tests"
    tests.mkdir()
    copy = tests / "test_no_private_data.py"
    copy.write_text(Path(check.__file__).read_text(encoding="utf-8"), encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    clean = {k: v for k, v in os.environ.items() if not k.startswith("KITCHEN_")}
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"{copy}::test_local_denylist"],
        cwd=tmp_path, env={**clean, **env}, capture_output=True, text=True)


def test_windows_drive_paths_are_caught():
    sample = "C:" + "\\work\\client\\notes.html"
    assert check.DRIVE_PATH.search(sample) and check.DRIVE_PATH.search(sample.replace("\\", "\\\\"))
    for fine in ("https://example.com/a/b", "a:b", r"\d\d:\d\d", "C:", r"C:\\"):
        assert not check.DRIVE_PATH.search(fine), fine


def test_missing_list_skips_by_default(tmp_path):
    done = run(tmp_path)
    assert done.returncode == 0 and "1 skipped" in done.stdout


def test_missing_list_fails_when_required(tmp_path):
    done = run(tmp_path, KITCHEN_REQUIRE_DENYLIST="1")
    assert done.returncode == 1 and "required" in done.stdout


def test_empty_list_fails_when_required(tmp_path):
    (tmp_path / ".private-denylist").write_text("# only a comment\n", encoding="utf-8")
    done = run(tmp_path, KITCHEN_REQUIRE_DENYLIST="1")
    assert done.returncode == 1 and "required" in done.stdout


def test_listed_term_is_found(tmp_path):
    (tmp_path / ".private-denylist").write_text("acme-secret\n", encoding="utf-8")
    (tmp_path / "notes.md").write_text("from the Acme-Secret project\n", encoding="utf-8")
    done = run(tmp_path, KITCHEN_REQUIRE_DENYLIST="1")
    assert done.returncode == 1 and "notes.md:1" in done.stdout
