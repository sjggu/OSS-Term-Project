import cv2
from grayscale import convert_to_grayscale


def main():
    input_path = "input.jpg"
    output_path = "output.jpg"

    image = cv2.imread(input_path)
    if image is None:
        print(f"오류: {input_path} 파일을 찾을 수 없습니다.")
        return

    
    result = convert_to_grayscale(image, invert=False)
    cv2.imwrite(output_path, result)
    print(f"변환 완료! 저장된 파일: {output_path}")


if __name__ == "__main__":
    main()