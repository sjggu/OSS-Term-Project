# 📷 FilmFX - OpenCV 필름 사진 효과 변환기

디지털 사진을 **필름 카메라로 찍은 것 같은 느낌**으로 바꿔 주는 오픈소스 명령줄 프로그램입니다.
OpenCV와 NumPy만으로 필름 특유의 톤 커브, 색감, 입자(그레인), 비네팅, 라이트 릭, 날짜 스탬프를 재현합니다.

## 1. 프로젝트 개요

- 필름 사진의 대표적인 특징을 **개별 효과 함수**로 나누어 구현하고(`filmfx/effects.py`),
  이를 조합해 **필름 종류별 프리셋**을 만들었습니다(`filmfx/presets.py`).
- 사진 한 장뿐 아니라 **폴더 단위 일괄 변환**을 지원합니다.
- 한글 파일명/경로도 처리할 수 있습니다.
- 직접 만든 패키지 `filmfx`를 다른 파이썬 코드에서 `import`해서 쓸 수도 있습니다.

| 효과 | 설명 | 사용한 OpenCV 기능 |
|---|---|---|
| 톤 커브 / 색감 | 대비 조절, 어두운 부분 띄우기(바랜 느낌), 채널별 색 보정 | `cv2.LUT` |
| 채도 | 채도 조절, 흑백 변환 | `cv2.cvtColor`, `cv2.addWeighted` |
| 그레인 | 필름 입자 노이즈 | `cv2.randn`, `cv2.resize` |
| 비네팅 | 가장자리 어둡게 | `cv2.getGaussianKernel`, `cv2.multiply` |
| 라이트 릭 | 빛샘(주황빛 번짐), 스크린 합성 | `cv2.ellipse`, `cv2.GaussianBlur` |
| 날짜 스탬프 | 옛날 필름카메라식 주황색 날짜 | `cv2.putText` |

### 프리셋

| 이름 | 느낌 |
|---|---|
| `portra` | 따뜻하고 부드러운 컬러 네거티브 (기본값) |
| `bw` | 대비가 강하고 입자가 굵은 흑백 |
| `vintage` | 누렇게 바랜 옛날 사진 + 라이트 릭 |
| `cool` | 푸른 그림자의 차가운 시네마 톤 |

## 2. 데모

원본(왼쪽 위)과 각 프리셋 적용 결과 (`--date` 옵션 사용)

![demo](samples/demo.jpg)

## 3. 사용한 패키지와 버전

| 패키지 | 버전 |
|---|---|
| Python | 3.10 이상 (3.13에서 테스트) |
| opencv-python | 4.8 이상 (5.0.0에서 테스트) |
| numpy | 1.24 이상 (2.5에서 테스트) |

설치:

```bash
pip install -r requirements.txt
```

## 4. 실행 방법

```bash
# 프리셋 목록 보기
python main.py --list

# 기본(portra) 프리셋 → photo_film.jpg 로 저장
python main.py photo.jpg

# 흑백 필름 + 저장 위치 지정
python main.py photo.jpg -p bw -o result.jpg

# 빈티지 + 날짜 스탬프 (값을 안 주면 오늘 날짜)
python main.py photo.jpg -p vintage --date
python main.py photo.jpg -p vintage --date "'98 07 21"

# 그레인 / 비네팅 세기 직접 조절
python main.py photo.jpg -p cool --grain 25 --vignette 0.7

# 폴더 안의 사진 전부 변환 → photos_film/ 폴더에 저장
python main.py photos/ -p portra
```

### 파이썬 코드에서 패키지로 사용

```python
import cv2
import filmfx
from filmfx import effects

img = cv2.imread("photo.jpg")
out = filmfx.apply(img, "vintage")      # 프리셋 적용
out = effects.date_stamp(out)           # 개별 효과도 사용 가능
cv2.imwrite("photo_vintage.jpg", out)
```

## 5. 폴더 구조

```
202633955_서민서/
├── main.py            # 명령줄 실행 파일
├── requirements.txt
├── filmfx/            # 직접 만든 패키지
│   ├── __init__.py
│   ├── effects.py     # 개별 효과 함수
│   └── presets.py     # 필름 프리셋
└── samples/           # 데모 이미지
```

## 6. 참고 자료

- OpenCV 공식 문서 - Look Up Table(`cv2.LUT`), 산술 연산, 그리기 함수: https://docs.opencv.org/
- NumPy 공식 문서: https://numpy.org/doc/
- 강의 예시 프로젝트: https://github.com/Practical-CV/Measuring-Size-of-Objects-with-OpenCV
- 스크린(screen) 블렌딩 공식: https://en.wikipedia.org/wiki/Blend_modes#Screen
- 코드 작성에 AI 도구(Claude)의 도움을 받았습니다.
