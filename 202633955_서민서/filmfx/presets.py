"""필름 종류를 흉내 낸 프리셋. 각 프리셋은 effects 함수들의 조합이다."""
from __future__ import annotations

import numpy as np

from . import effects as fx

PRESETS = {
    "portra": "따뜻하고 부드러운 컬러 네거티브 느낌 (인물·일상 사진용)",
    "bw": "대비가 강하고 입자가 굵은 흑백 필름 느낌",
    "vintage": "누렇게 바랜 옛날 사진 + 라이트 릭",
    "cool": "푸른 그림자의 차가운 시네마 톤",
}


def apply(img: np.ndarray, preset: str = "portra", grain: float | None = None,
          vignette: float | None = None, seed: int | None = None) -> np.ndarray:
    """프리셋을 적용한다. grain / vignette 를 주면 프리셋 기본값 대신 사용한다."""
    if preset not in PRESETS:
        raise ValueError(f"알 수 없는 프리셋: {preset} (사용 가능: {', '.join(PRESETS)})")

    if preset == "portra":
        out = fx.tone(img, contrast=0.92, lift=12, rgb_gain=(1.04, 1.0, 0.93))
        out = fx.saturation(out, 0.9)
        g, v = 8, 0.35
    elif preset == "bw":
        out = fx.saturation(img, 0.0)
        out = fx.tone(out, contrast=1.3, lift=6)
        g, v = 20, 0.45
    elif preset == "vintage":
        out = fx.saturation(img, 0.7)
        out = fx.tone(out, contrast=0.85, lift=35, rgb_gain=(1.05, 0.98, 0.82))
        out = fx.light_leak(out, strength=0.45, side="left")
        g, v = 14, 0.5
    else:  # cool
        out = fx.tone(img, contrast=1.12, lift=10, rgb_gain=(0.94, 1.0, 1.08))
        out = fx.saturation(out, 0.85)
        g, v = 10, 0.4

    out = fx.vignette(out, v if vignette is None else vignette)
    out = fx.grain(out, g if grain is None else grain, size=1.5 if preset == "bw" else 1.0, seed=seed)
    return out
