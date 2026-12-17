"""전광판 문자 이미지 단계별 전처리 (Step 1~3)"""
import cv2
import numpy as np

SIZE = 32


def to_gray(img):
    return img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def _resize(img):
    return cv2.resize(img, (SIZE, SIZE), interpolation=cv2.INTER_AREA)


def step1(img):
    """기준: 흑백 변환 + 크기 통일"""
    return _resize(to_gray(img))


def step2(img):
    """경계를 보존하면서 노이즈 제거 (Bilateral Filter)"""
    return _resize(cv2.bilateralFilter(to_gray(img), 7, 50, 50))


def step3(img):
    """Bilateral -> Morphological Gradient -> Otsu -> Dilation"""
    x = cv2.bilateralFilter(to_gray(img), 7, 50, 50)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    x = cv2.morphologyEx(x, cv2.MORPH_GRADIENT, kernel)
    _, x = cv2.threshold(x, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    x = cv2.dilate(x, kernel, iterations=1)
    return _resize(x)


STEPS = {"step1": step1, "step2": step2, "step3": step3}


def normalize(img):
    """CNN 입력: 1x32x32, 0~1"""
    return (img.astype(np.float32) / 255.0)[None, :, :]
