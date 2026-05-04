import cv2

def convert_to_sketch(img):

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    inv = cv2.bitwise_not(gray)

    blur = cv2.GaussianBlur(inv, (21,21), 0)

    inv_blur = cv2.bitwise_not(blur)

    sketch = cv2.divide(gray, inv_blur, scale=256.0)

    sketch = cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)

    return sketch