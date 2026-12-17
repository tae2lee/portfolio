"""실행: python main.py            (가상 입력)
         python main.py --camera --model pose_landmarker_lite.task
"""
import argparse
import json
import threading
import time

from app.alerts import Alerter
from app.analyzer import Analyzer
from app.bus import create_bus
from app.estimator import CameraEstimator, MockEstimator
from app.server import create_app
from app.store import Store

FPS = 10


def loop(estimator, analyzer, bus, alerter):
    seconds = analyzer.calib_cfg["seconds"]
    print(f"{seconds}초 동안 바른 자세를 유지하세요")
    samples, end = [], time.time() + seconds
    while time.time() < end:
        pose = estimator.read()
        if pose:
            samples.append(pose)
        time.sleep(1 / FPS)
    try:
        analyzer.calibrate(samples)
        print("보정 완료")
    except ValueError as e:
        print(f"보정 실패, 기본 기준 사용: {e}")

    last = 0
    while True:
        now = time.time()
        result = analyzer.update(estimator.read(), now)
        for name in result["alerts"]:
            alerter.fire(name)
        if result["alerts"] or now - last >= 1:
            bus.publish({"ts": now, **result})
            last = now
        time.sleep(1 / FPS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--camera", action="store_true")
    ap.add_argument("--model", default="pose_landmarker_lite.task")
    ap.add_argument("--no-sound", action="store_true")
    ap.add_argument("--no-vibration", action="store_true")
    args = ap.parse_args()

    with open("config.json", encoding="utf-8") as f:
        config = json.load(f)
    estimator = CameraEstimator(args.model) if args.camera else MockEstimator(FPS)
    bus = create_bus(config["mqtt"])
    store = Store(config["database"])
    bus.subscribe(store.save)
    alerter = Alerter(not args.no_sound, not args.no_vibration)
    threading.Thread(target=loop, args=(estimator, Analyzer(config), bus, alerter), daemon=True).start()
    create_app(bus, store).run(host="127.0.0.1", port=5000, threaded=True)


if __name__ == "__main__":
    main()
