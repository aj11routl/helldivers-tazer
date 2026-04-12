# import mss
import numpy as np
import cv2
import os
import pytesseract


def main():
    # 1. get image from image folder
    # 2. detect the word eliminated

    # 1 - get image
    path = "src/data/img1.jpg"
    print(path)
    image = cv2.imread(path, cv2.IMREAD_COLOR)
    if image is None:
        raise FileNotFoundError(f"Failed to load image at path.")

    h, w = image.shape[:2]
    roi = image[int(h*0.4):int(h*0.6), int(w*0.2):int(w*0.8)]

    # convert to HSV (red should stand out better than gray)
    image = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # mask to see only red colour
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])
    mask1 = cv2.inRange(image, lower_red1, upper_red1)
    mask2 = cv2.inRange(image, lower_red2, upper_red2)

    mask = mask1 | mask2

    # clean
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.dilate(mask, kernel, iterations=1)

    # invert for tesseract
    processed = cv2.bitwise_not(mask)
    # resize again
    # processed = cv2.resize(processed, None, fx=2, fy=2)
    # resize image
    scale = 0.25
    image = cv2.resize(processed, None, fx=scale, fy=scale,
                       interpolation=cv2.INTER_AREA)

    # show image
    cv2.imshow("image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    # image gotten --------------------

    # 2 - pytesseract: look at words on screen
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    # config = "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # psm 3 (default psm) seems to work best, though it usually throws in some other characters
    config = "--psm 3"
    text = pytesseract.image_to_string(image, config=config)
    print(text)

    if "ELIMINATED" in text:
        print("Text 'ELIMINATED' detected")


if __name__ == "__main__":
    main()
