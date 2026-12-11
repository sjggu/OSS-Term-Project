"""필름 사진 효과 변환기 - 명령줄 실행 파일.

예)
    python main.py photo.jpg                      # portra 프리셋, photo_film.jpg 로 저장
    python main.py photo.jpg -p bw -o out.jpg     # 흑백 필름
    python main.py photos/ -p vintage --date      # 폴더 안 사진 전부 + 날짜 스탬프
    python main.py --list                         # 프리셋 목록
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

import filmfx
from filmfx import effects

IMG_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def imread_unicode(path: Path):
    """한글 경로도 읽을 수 있도록 numpy로 읽은 뒤 디코딩한다."""
    data = np.fromfile(str(path), dtype=np.uint8)
    return cv2.imdecode(data, cv2.IMREAD_COLOR)


def imwrite_unicode(path: Path, img) -> bool:
    ok, buf = cv2.imencode(path.suffix or ".jpg", img)
    if ok:
        buf.tofile(str(path))
    return ok


def process(src: Path, dst: Path, args) -> None:
    img = imread_unicode(src)
    if img is None:
        print(f"[건너뜀] 이미지를 읽을 수 없음: {src}")
        return
    out = filmfx.apply(img, args.preset, grain=args.grain, vignette=args.vignette, seed=args.seed)
    if args.date is not None:
        out = effects.date_stamp(out, args.date or None)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if imwrite_unicode(dst, out):
        print(f"[완료] {src} -> {dst}")
    else:
        print(f"[실패] 저장할 수 없음: {dst}")


def main() -> int:
    p = argparse.ArgumentParser(description="디지털 사진을 필름 카메라 느낌으로 바꿔 주는 변환기")
    p.add_argument("input", nargs="?", help="입력 이미지 파일 또는 폴더")
    p.add_argument("-o", "--output", help="출력 파일(또는 폴더) 경로")
    p.add_argument("-p", "--preset", default="portra", choices=list(filmfx.PRESETS), help="필름 프리셋")
    p.add_argument("--grain", type=float, help="그레인 세기 (예: 0 ~ 30)")
    p.add_argument("--vignette", type=float, help="비네팅 세기 (0 ~ 1)")
    p.add_argument("--date", nargs="?", const="", default=None,
                   help="날짜 스탬프 추가. 값을 주면 그 글자를 찍음 (예: --date \"'98 07 21\")")
    p.add_argument("--seed", type=int, help="그레인 난수 시드 (같은 결과 재현용)")
    p.add_argument("--list", action="store_true", help="프리셋 목록 출력")
    args = p.parse_args()

    if args.list:
        for name, desc in filmfx.PRESETS.items():
            print(f"  {name:8s} {desc}")
        return 0
    if not args.input:
        p.print_help()
        return 1

    src = Path(args.input)
    if src.is_dir():
        out_dir = Path(args.output) if args.output else src.parent / f"{src.name}_film"
        files = sorted(f for f in src.iterdir() if f.suffix.lower() in IMG_EXT)
        if not files:
            print("폴더에 이미지가 없습니다.")
            return 1
        for f in files:
            process(f, out_dir / f.name, args)
    elif src.is_file():
        dst = Path(args.output) if args.output else src.with_name(f"{src.stem}_film{src.suffix}")
        process(src, dst, args)
    else:
        print(f"입력 경로를 찾을 수 없습니다: {src}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
