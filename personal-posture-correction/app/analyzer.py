"""관절 좌표 -> 각도 -> 자세 판정 -> 경고 여부"""
import math
from collections import deque
from statistics import median

from sklearn.ensemble import IsolationForest


def angle_from_vertical(lower, upper):
    """수직선에서 앞(화면 오른쪽)으로 기운 각도"""
    return math.degrees(math.atan2(upper[0] - lower[0], lower[1] - upper[1]))


class FeatureExtractor:
    KEYS = ("neck", "torso", "ankle_drop", "ankle_vis", "knee_vis")

    def extract(self, pose):
        torso_len = max(math.dist(pose["shoulder"], pose["hip"]), 1e-6)
        return {
            "neck": angle_from_vertical(pose["shoulder"], pose["ear"]),
            "torso": angle_from_vertical(pose["hip"], pose["shoulder"]),
            "ankle_drop": (pose["ankle"][1] - pose["knee"][1]) / torso_len,
            "ankle_vis": pose["ankle_vis"],
            "knee_vis": pose["knee_vis"],
        }


class Analyzer:
    def __init__(self, config):
        self.rules = config["rules"]
        self.alert_cfg = config["alert"]
        self.calib_cfg = config["calibration"]
        self.extractor = FeatureExtractor()
        self.window = deque(maxlen=self.alert_cfg["smooth_frames"])
        self.since = {}
        self.last_alert = {}
        self.baseline = None
        self.model = None

    @staticmethod
    def _vector(f):
        return [f["neck"], f["torso"], f["ankle_drop"], f["ankle_vis"]]

    def calibrate(self, poses):
        """바른 자세 표본으로 개인 기준값과 이상 탐지 모델 생성"""
        if len(poses) < self.calib_cfg["min_samples"]:
            raise ValueError("보정 표본이 부족함")
        feats = [self.extractor.extract(p) for p in poses]
        self.baseline = {k: median(f[k] for f in feats) for k in ("neck", "torso")}
        self.model = IsolationForest(n_estimators=100, contamination=0.02, random_state=0)
        self.model.fit([self._vector(f) for f in feats])
        self.since.clear()

    def limits(self):
        r = self.rules
        if self.baseline is None:
            return r["neck_max"], r["torso_max"]
        return (min(r["neck_max"], self.baseline["neck"] + r["neck_margin"]),
                min(r["torso_max"], self.baseline["torso"] + r["torso_margin"]))

    def _judge(self, f):
        neck_max, torso_max = self.limits()
        found = []
        if f["neck"] > neck_max:
            found.append("TURTLE_NECK")
        if f["torso"] > torso_max:
            found.append("SLOUCH")
        r = self.rules
        if f["knee_vis"] >= r["vis_min"]:
            if f["ankle_vis"] < r["vis_min"] or f["ankle_drop"] < r["ankle_drop_min"]:
                found.append("CROSS_LEG")
        if not found and self.model is not None:
            if self.model.decision_function([self._vector(f)])[0] < -0.1:
                found.append("ANOMALY")
        return found

    def update(self, pose, now):
        """한 프레임 처리. pose가 None이면 자리 비움"""
        if pose is None:
            self.window.clear()
            self.since.clear()
            return {"status": "AWAY", "alerts": [], "neck": None, "torso": None}

        self.window.append(self.extractor.extract(pose))
        f = {k: sum(x[k] for x in self.window) / len(self.window) for k in FeatureExtractor.KEYS}
        found = self._judge(f)

        for name in list(self.since):
            if name not in found:
                del self.since[name]
        alerts = []
        for name in found:
            start = self.since.setdefault(name, now)
            held = now - start >= self.alert_cfg["hold_sec"]
            cooled = now - self.last_alert.get(name, -1e9) >= self.alert_cfg["cooldown_sec"]
            if held and cooled:
                alerts.append(name)
                self.last_alert[name] = now
        return {"status": found[0] if found else "GOOD", "alerts": alerts,
                "neck": round(f["neck"], 1), "torso": round(f["torso"], 1)}
