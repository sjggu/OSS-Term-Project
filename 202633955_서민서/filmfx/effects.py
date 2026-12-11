"""필름 사진 느낌을 내는 개별 효과 함수 모음.

모든 함수는 BGR uint8 이미지(OpenCV 기본 형식)를 받아 같은 형식으로 돌려준다.
"""
from __future__ import annotations

import datetime as _dt

import cv2
import numpy as np


def _curve_lut(contrast: float = 1.0, lift: int = 0, gain: float = 1.0) -> np.ndarray:
    """S자 톤 커브 + 블랙 띄우기(lift) + 밝기 배율(gain)을 하나의 256칸 LUT로 만든다."""
    x = np.arange(256, dtype=np.float32) / 255.0
    # contrast > 1 이면 S자 커브(대비 증가), < 1 이면 평평하게(대비 감소)
    y = 0.5 + (x - 0.5) * contrast
    y = np.clip(y, 0.0, 1.0)
    y = y * gain
    y = lift / 255.0 + y * (1.0 - lift / 255.0)  # 가장 어두운 부분을 회색 쪽으로 띄움 (바랜 필름 느낌)
    return np.clip(y * 255.0, 0, 255).astype(np.uint8)


def tone(img: np.ndarray, contrast: float = 1.0, lift: int = 0,
         rgb_gain: tuple[float, float, float] = (1.0, 1.0, 1.0)) -> np.ndarray:
    """채널별 톤 커브를 적용해 대비와 색감(웜/쿨 톤)을 조정한다."""
    r, g, b = rgb_gain
    b_ch, g_ch, r_ch = cv2.split(img)
    b_ch = cv2.LUT(b_ch, _curve_lut(contrast, lift, b))
    g_ch = cv2.LUT(g_ch, _curve_lut(contrast, lift, g))
    r_ch = cv2.LUT(r_ch, _curve_lut(contrast, lift, r))
    return cv2.merge([b_ch, g_ch, r_ch])


def saturation(img: np.ndarray, amount: float = 1.0) -> np.ndarray:
    """채도 조절. 0이면 흑백, 1이면 원본, 1보다 크면 더 진하게."""
    gray = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(img, amount, gray, 1.0 - amount, 0)


def grain(img: np.ndarray, strength: float = 12.0, size: float = 1.0, seed: int | None = None) -> np.ndarray:
    """필름 입자(그레인) 노이즈를 더한다. size가 클수록 입자가 굵어진다."""
    if strength <= 0:
        return img
    h, w = img.shape[:2]
    sh, sw = max(1, int(h / size)), max(1, int(w / size))
    if seed is not None:
        cv2.setRNGSeed(seed)
    noise = np.empty((sh, sw), np.int16)
    cv2.randn(noise, 0, strength)
    if (sh, sw) != (h, w):
        noise = cv2.resize(noise.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR).astype(np.int16)
    noise3 = cv2.merge([noise, noise, noise])  # 단색 그레인 (실제 필름처럼 밝기 위주)
    out = cv2.add(img.astype(np.int16), noise3)
    return np.clip(out, 0, 255).astype(np.uint8)


def vignette(img: np.ndarray, strength: float = 0.5) -> np.ndarray:
    """가장자리를 어둡게 하는 비네팅. strength 0~1."""
    if strength <= 0:
        return img
    h, w = img.shape[:2]
    kx = cv2.getGaussianKernel(w, w * 0.55)
    ky = cv2.getGaussianKernel(h, h * 0.55)
    mask = ky @ kx.T
    mask = mask / mask.max()
    mask = 1.0 - strength * (1.0 - mask)
    mask8 = (mask * 255).astype(np.uint8)
    return cv2.multiply(img, cv2.merge([mask8] * 3), scale=1 / 255.0)


def light_leak(img: np.ndarray, strength: float = 0.35, side: str = "left",
               color_bgr: tuple[int, int, int] = (40, 110, 255)) -> np.ndarray:
    """필름이 빛에 새어 생기는 주황빛 번짐(라이트 릭)을 스크린 합성으로 더한다."""
    if strength <= 0:
        return img
    h, w = img.shape[:2]
    # 작은 크기에서 만들어 확대 (넓은 블러는 축소해서 하는 게 빠름)
    sh, sw = max(8, h // 4), max(8, w // 4)
    small = np.zeros((sh, sw), np.uint8)
    cx = int(sw * (0.05 if side == "left" else 0.95))
    cv2.ellipse(small, (cx, int(sh * 0.4)), (sw // 5, sh // 2), 15, 0, 360, 255, -1, cv2.LINE_AA)
    small = cv2.GaussianBlur(small, (0, 0), sigmaX=sw / 10)
    m = cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR)
    m = (m.astype(np.float32) / 255.0 * strength)
    leak = np.empty_like(img)
    for i in range(3):
        leak[..., i] = (m * color_bgr[i]).astype(np.uint8)
    # screen 합성: 1 - (1-a)(1-b)
    inv = cv2.multiply(cv2.bitwise_not(img), cv2.bitwise_not(leak), scale=1 / 255.0)
    return cv2.bitwise_not(inv)


def date_stamp(img: np.ndarray, text: str | None = None) -> np.ndarray:
    """오른쪽 아래에 옛날 필름카메라 스타일의 주황색 날짜를 찍는다."""
    if text is None:
        text = _dt.date.today().strftime("'%y %m %d")
    h, w = img.shape[:2]
    scale = max(0.4, w / 900)
    thick = max(1, int(round(scale * 2)))
    (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_DUPLEX, scale, thick)
    org = (w - tw - int(w * 0.04), h - int(h * 0.05))
    glow = np.zeros_like(img)
    cv2.putText(glow, text, org, cv2.FONT_HERSHEY_DUPLEX, scale, (30, 120, 255), thick * 3, cv2.LINE_AA)
    glow = cv2.GaussianBlur(glow, (0, 0), sigmaX=scale * 3)
    out = cv2.add(img, glow)
    cv2.putText(out, text, org, cv2.FONT_HERSHEY_DUPLEX, scale, (60, 150, 255), thick, cv2.LINE_AA)
    return out
