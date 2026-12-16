"""The specialists pack: shape of each folder, the two scripts offline, and how the model is called."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "specialists"
sys.path.insert(0, str(PACK))
import council  # noqa: E402
import prove  # noqa: E402

NAMES = sorted(p.name for p in PACK.iterdir() if (p / "essencia.md").is_file())


@pytest.mark.parametrize("script", ["prove.py", "council.py"])
def test_selftest(script):
    done = subprocess.run([sys.executable, str(PACK / script), "--selftest"], capture_output=True, text=True)
    assert done.returncode == 0 and "selftest ok" in done.stdout, done.stderr


def test_every_specialist_has_cases_and_a_row_in_the_readme():
    cases = json.loads((PACK / "cases.json").read_text(encoding="utf-8"))
    readme = (PACK / "README.md").read_text(encoding="utf-8")
    assert NAMES and sorted(cases) == NAMES
    assert all(f"]({name}/essencia.md)" in readme for name in NAMES)


@pytest.mark.parametrize("name", NAMES)
def test_essence_fits_the_prompt_and_points_to_its_manual(name):
    essence = (PACK / name / "essencia.md").read_text(encoding="utf-8")
    manual = (PACK / name / "manual.md").read_text(encoding="utf-8")
    assert len(essence) <= 3400 and len(manual.splitlines()) <= 350
    assert "Manual: manual.md" in essence
    assert len(re.findall(r"^## ", manual, re.M)) >= 8, "the specialist greps by heading"


@pytest.mark.parametrize("folder", [None, PACK / NAMES[0]], ids=["plain", "specialist"])
def test_calls_are_isolated_in_a_temporary_folder(folder, monkeypatch):
    seen = {}

    def fake(cmd, **kw):
        seen.update(cmd=cmd, room=sorted(p.name for p in Path(kw["cwd"]).iterdir()), **kw)
        return subprocess.CompletedProcess(cmd, 0, '{"result": "ok", "total_cost_usd": 0.5}', "")

    monkeypatch.setattr(prove.shutil, "which", lambda _: "claude")
    monkeypatch.setattr(prove.subprocess, "run", fake)
    assert prove.ask("caso", "sistema", "sonnet", folder) == ("ok", 0.5)
    cmd = seen["cmd"]
    assert "--strict-mcp-config" in cmd and cmd[cmd.index("--setting-sources") + 1] == "project"
    assert cmd[cmd.index("--tools") + 1] == ("Read,Grep" if folder else "")
    assert "--allowedTools" not in cmd, "pre-approving Read would open every file on the machine"
    assert seen["room"] == (["essencia.md", "manual.md"] if folder else []), "the cases must not be in there"
    assert ROOT not in Path(seen["cwd"]).resolve().parents, "a CLAUDE.md above it would change the answer"
    assert seen["input"] == "caso" and "caso" not in cmd, "the text goes through stdin, not the command line"


def test_a_failed_run_is_reported_and_never_scored(monkeypatch):
    def broken(*_a, **_k):
        raise RuntimeError("overloaded")

    monkeypatch.setattr(prove, "ask", broken)
    case = {"caso": "x", "esperado": ["a", "b", "c"], "fatal": ["d"]}
    row = prove.run_one(NAMES[0], 1, case, False, "sonnet", "opus")
    assert "score" not in row and "overloaded" in row["error"]


def test_praise_goes_back_once_to_be_rewritten(monkeypatch):
    replies = iter([("Excelente ideia! VOTO: segue", 0.1), ("Falta o custo. VOTO: segue se", 0.1)])
    monkeypatch.setattr(council, "ask", lambda *_a, **_k: next(replies))
    text, usd, praised = council.speak("produto", council.OPINION, "ideia")
    assert text.startswith("Falta") and round(usd, 2) == 0.2 and not praised
