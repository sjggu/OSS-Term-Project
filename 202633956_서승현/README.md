# 자동 얼굴 모자이크(비식별화) 프로그램

## 1. 프로젝트 개요
사진 속 인물의 정면 얼굴을 자동으로 탐지하고 모자이크 처리를 적용해 개인정보를 보호하는 Python 기반 이미지 처리 프로그램입니다. 
얼굴 탐지 및 모자이크 처리를 담당하는 커스텀 모듈(`face_blur.py`)과 실행 파일(`main.py`)로 기능을 분리하여 구현했습니다.

## 2. 데모 예시
| 원본 이미지 (`input.jpg`) | 모자이크 결과 이미지 (`output.jpg`) |
| :---: | :---: |
| ![원본 이미지](input.jpg) | ![모자이크 결과 이미지](output.jpg) |

## 3. 사용한 패키지 및 버전
- Python 3.14
- `opencv-python` (버전: 4.10.0)

### 패키지 설치 방법
```bash
pip install opencv-python
```

## 4. 실행 방법
1. 모자이크를 적용할 원본 이미지를 `input.jpg` 이름으로 현재 폴더(`202633956_서승현`)에 위치시킵니다.
2. 터미널에서 아래 명령어를 입력해 실행합니다.
```bash
python main.py
```
3. 실행이 완료되면 동일 폴더 내에 모자이크가 적용된 `output.jpg` 파일이 생성됩니다.

## 5. 참고 자료
- OpenCV 공식 문서 - Cascade Classifier (Haar Cascade 얼굴 탐지): [https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html)
- OpenCV 공식 문서 - 이미지 크기 조절 (`cv2.resize`): [https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html](https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html)