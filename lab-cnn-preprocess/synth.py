"""LED 전광판 문자를 흉내 낸 합성 데이터 (실제 연구 데이터 아님)"""
import cv2
import numpy as np

CLASSES = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def render(ch, rng):
    mask = np.zeros((32, 32), np.uint8)
    cv2.putText(mask, ch, (6, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.9, 255, 2)
    shift = np.float32([[1, 0, rng.integers(-3, 4)], [0, 1, rng.integers(-3, 4)]])
    mask = cv2.warpAffine(mask, shift, (32, 32))
    mask = cv2.resize(mask, (32, 32), interpolation=cv2.INTER_NEAREST)

    # 2픽셀 간격의 LED 점, 일부는 꺼짐
    img = np.zeros((64, 64), np.float32)
    on, off = rng.uniform(110, 230), rng.uniform(10, 50)
    for y in range(32):
        for x in range(32):
            lit = mask[y, x] > 127 and rng.random() > 0.08
            cv2.circle(img, (x * 2 + 1, y * 2 + 1), 1, float(on if lit else off), -1)

    img = cv2.GaussianBlur(img, (0, 0), rng.uniform(0.3, 1.2))      # 빛 번짐
    img += rng.normal(0, rng.uniform(8, 35), img.shape)             # 노이즈
    img = img * rng.uniform(0.6, 1.1) + rng.uniform(0, 40)          # 대비, 밝기
    return np.clip(img, 0, 255).astype(np.uint8)


def make_set(per_class, seed):
    rng = np.random.default_rng(seed)
    images, labels = [], []
    for label, ch in enumerate(CLASSES):
        for _ in range(per_class):
            images.append(render(ch, rng))
            labels.append(label)
    return images, np.array(labels)
