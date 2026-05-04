import cv2
import numpy as np

def enhance_image(img):

    
    denoise = cv2.fastNlMeansDenoisingColored(
        img, None, 10, 10, 7, 21
    )

    
    kernel = np.array([
        [0,-1,0],
        [-1,5,-1],
        [0,-1,0]
    ])

    sharp = cv2.filter2D(denoise, -1, kernel)

    return sharp