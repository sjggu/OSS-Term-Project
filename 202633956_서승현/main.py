import cv2
from face_blur import detect_faces, apply_mosaic

def main():
    input_path = "input.jpg"
    output_path = "output.jpg"

    image = cv2.imread(input_path)
    if image is None:
        print("오류: input.jpg 파일을 찾을 수 없습니다.")
        return

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = detect_faces(gray)
    print(f"탐지된 얼굴 수: {len(faces)}명")

    output_image = apply_mosaic(image, faces, ratio=0.05)
    cv2.imwrite(output_path, output_image)
    print(f"모자이크 처리 완료! 저장된 파일: {output_path}")

if __name__ == "__main__":
    main()