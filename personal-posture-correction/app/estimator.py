"""입력 계층: 가상 자세(Mock) 또는 카메라 + MediaPipe"""
import random
from abc import ABC, abstractmethod


class PoseEstimator(ABC):
    @abstractmethod
    def read(self):
        """자세 dict 또는 None(사람 없음)"""


BASE = {"hip": (300, 300), "shoulder": (302, 170), "ear": (312, 112),
        "knee": (410, 302), "ankle": (412, 425), "ankle_vis": 0.95, "knee_vis": 0.9}
MOCK_POSES = {
    "GOOD": BASE,
    "TURTLE_NECK": {**BASE, "shoulder": (312, 174), "ear": (362, 128)},
    "SLOUCH": {**BASE, "hip": (296, 302), "shoulder": (360, 192), "ear": (380, 134)},
    "CROSS_LEG": {**BASE, "knee": (395, 284), "ankle": (330, 300), "ankle_vis": 0.15},
}


def jitter(pose, rng, scale=1.2):
    out = dict(pose)
    for key in ("hip", "shoulder", "ear", "knee", "ankle"):
        out[key] = (pose[key][0] + rng.uniform(-scale, scale), pose[key][1] + rng.uniform(-scale, scale))
    return out


class MockEstimator(PoseEstimator):
    SCENARIO = ("GOOD", "TURTLE_NECK", "GOOD", "SLOUCH", "GOOD", "CROSS_LEG")

    def __init__(self, fps=10, seconds_each=8, seed=0):
        self.frames_each = fps * seconds_each
        self.count = 0
        self.rng = random.Random(seed)

    def read(self):
        name = self.SCENARIO[(self.count // self.frames_each) % len(self.SCENARIO)]
        self.count += 1
        return jitter(MOCK_POSES[name], self.rng)


class CameraEstimator(PoseEstimator):
    """측면 카메라. 실제 기기 검증 전"""

    # MediaPipe Pose 관절 번호 (왼쪽, 오른쪽)
    JOINTS = {"ear": (7, 8), "shoulder": (11, 12), "hip": (23, 24), "knee": (25, 26), "ankle": (27, 28)}

    def __init__(self, model_path, camera=0):
        import cv2
        import mediapipe as mp
        from mediapipe.tasks import python
        from mediapipe.tasks.python import vision

        self.cv2, self.mp = cv2, mp
        options = vision.PoseLandmarkerOptions(base_options=python.BaseOptions(model_asset_path=model_path))
        self.landmarker = vision.PoseLandmarker.create_from_options(options)
        self.capture = cv2.VideoCapture(camera)
        if not self.capture.isOpened():
            raise RuntimeError("카메라를 열 수 없음")

    def read(self):
        ok, frame = self.capture.read()
        if not ok:
            return None
        rgb = self.cv2.cvtColor(frame, self.cv2.COLOR_BGR2RGB)
        result = self.landmarker.detect(self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb))
        if not result.pose_landmarks:
            return None
        points = result.pose_landmarks[0]
        side = 0 if points[11].visibility >= points[12].visibility else 1
        height, width = frame.shape[:2]
        pose = {name: (points[ids[side]].x * width, points[ids[side]].y * height) for name, ids in self.JOINTS.items()}
        # 각도 공식은 오른쪽을 바라보는 화면 기준이므로 왼쪽을 보면 좌우 반전
        if points[0].x * width < pose["ear"][0]:
            pose = {k: (width - x, y) for k, (x, y) in pose.items()}
        pose["ankle_vis"] = points[self.JOINTS["ankle"][side]].visibility
        pose["knee_vis"] = points[self.JOINTS["knee"][side]].visibility
        return pose
