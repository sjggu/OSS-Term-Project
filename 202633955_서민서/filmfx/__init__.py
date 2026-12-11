"""filmfx: OpenCV로 디지털 사진에 필름 카메라 느낌을 입히는 패키지."""
from .presets import PRESETS, apply
from . import effects

__all__ = ["PRESETS", "apply", "effects"]
__version__ = "1.0.0"
