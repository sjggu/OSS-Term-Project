import cv2

def detect_faces(gray_image):
    # OpenCV 기본 제공 정면 얼굴 탐지 모델 로드
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)
    faces = face_cascade.detectMultiScale(
        gray_image,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )
    return faces

def apply_mosaic(image, faces, ratio=0.05):
    result = image.copy()
    for (x, y, w, h) in faces:
        face_roi = result[y:y+h, x:x+w]
        # 얼굴 영역을 작게 축소했다가 다시 확대하여 모자이크 효과 생성
        small_w = max(1, int(w * ratio))
        small_h = max(1, int(h * ratio))
        small = cv2.resize(face_roi, (small_w, small_h), interpolation=cv2.INTER_LINEAR)
        mosaic = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
        result[y:y+h, x:x+w] = mosaic
    return result