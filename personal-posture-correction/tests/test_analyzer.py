import json
import random
from pathlib import Path

import pytest

from app.analyzer import Analyzer
from app.estimator import MOCK_POSES, jitter
from app.store import Store

CONFIG = json.loads((Path(__file__).parent.parent / "config.json").read_text(encoding="utf-8"))


def run(analyzer, name, seconds, start=0.0):
    results = [analyzer.update(MOCK_POSES[name], start + i / 10) for i in range(int(seconds * 10) + 1)]
    return results[-1], [a for r in results for a in r["alerts"]]


@pytest.mark.parametrize("name", ["GOOD", "TURTLE_NECK", "SLOUCH", "CROSS_LEG"])
def test_status(name):
    last, _ = run(Analyzer(CONFIG), name, 1)
    assert last["status"] == name


def test_alert_needs_hold_time():
    assert run(Analyzer(CONFIG), "TURTLE_NECK", 2.9)[1] == []
    assert "TURTLE_NECK" in run(Analyzer(CONFIG), "TURTLE_NECK", 3.2)[1]


def test_alert_cooldown():
    a = Analyzer(CONFIG)
    assert run(a, "TURTLE_NECK", 20)[1].count("TURTLE_NECK") == 1
    assert "TURTLE_NECK" in run(a, "TURTLE_NECK", 20, start=20.1)[1]


def test_away():
    assert Analyzer(CONFIG).update(None, 0)["status"] == "AWAY"


def test_calibration_tightens_limit():
    a, rng = Analyzer(CONFIG), random.Random(0)
    a.calibrate([jitter(MOCK_POSES["GOOD"], rng) for _ in range(80)])
    neck_max, torso_max = a.limits()
    assert neck_max < 30 and torso_max < 20
    assert run(a, "GOOD", 1)[0]["status"] == "GOOD"


def test_calibration_needs_samples():
    with pytest.raises(ValueError):
        Analyzer(CONFIG).calibrate([MOCK_POSES["GOOD"]] * 5)


def test_store_summary(tmp_path):
    s = Store(tmp_path / "t.db")
    s.save({"ts": 1, "status": "GOOD", "neck": 1, "torso": 1, "alerts": []})
    s.save({"ts": 2, "status": "SLOUCH", "neck": 1, "torso": 30, "alerts": ["SLOUCH"]})
    assert s.summary() == {"alerts": 1, "good_ratio": 0.5}
