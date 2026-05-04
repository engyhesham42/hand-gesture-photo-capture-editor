import cv2

def convert_to_bw(img):
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    bw = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    return bw