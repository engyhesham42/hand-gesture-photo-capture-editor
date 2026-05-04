import numpy as np
import cv2
from cvzone.HandTrackingModule import HandDetector
import math
import cvzone
import time
#importing out files
from image_utils import enhance_image
from black_white import convert_to_bw
from cartoon_filter import convert_to_cartoon
from sketch_filter import convert_to_sketch


cap = cv2.VideoCapture(0)
cap.set(3,800)
cap.set(4,720)
cap.set(10,150)

detector = HandDetector(detectionCon=0.8, maxHands=1)

pixel_distances = [300,254,200,170,145,130,112,103,93,87,80,75,70,67,62,59,57]
real_distances  = [20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100]

coff = np.polyfit(pixel_distances, real_distances, 2)


def calculate_distance(lmlist):

    x1,y1,_ = lmlist[5]
    x2,y2,_ = lmlist[17]

    pixel_distance = int(math.sqrt((y2-y1)**2 + (x2-x1)**2))

    a,b,c = coff
    distance_cm = int(a*pixel_distance**2 + b*pixel_distance + c)

    return distance_cm


def get_color(distancecm):

    if distancecm <= 70:
        return (0,0,255)
    else:
        return (0,255,0)


def capture_if_thumb(hand, img,
                     capture_done,
                     counter,
                     countdown_active,
                     countdown_start,
                     countdown_time):

    fingers = detector.fingersUp(hand)

    mode = None

   
    if fingers == [1,0,0,0,0]:
        mode = "sharp"

    elif fingers == [1,1,0,0,0]:
        mode = "bw"

    elif fingers == [0,1,1,0,0]:
        mode = "cartoon"

    elif fingers == [0,1,1,1,0]:
        mode = "sketch"


    if mode and not capture_done and not countdown_active:
        countdown_active = True
        countdown_start = time.time()


   
    if countdown_active:

        elapsed = time.time() - countdown_start
        remaining = int(countdown_time - elapsed) + 1

        if remaining > 0:
            cv2.putText(
                img,
                str(remaining),
                (300,200),
                cv2.FONT_HERSHEY_SIMPLEX,
                5,
                (0,255,255),
                8
            )

        else:

            
            if mode == "sharp":
                enhanced_img = enhance_image(img)
                filename = f"captured_{counter}_sharp.png"
                cv2.imwrite(filename, enhanced_img)
                print("Sharp Image Captured")

            
            elif mode == "bw":
                bw_img = convert_to_bw(img)
                filename = f"captured_{counter}_bw.png"
                cv2.imwrite(filename, bw_img)
                print("Black & White Image Captured")

            
            elif mode == "cartoon":
                cartoon_img = convert_to_cartoon(img)
                filename = f"captured_{counter}_cartoon.png"
                cv2.imwrite(filename, cartoon_img)
                print("Cartoon Image Captured")

            
            elif mode == "sketch":
                sketch_img = convert_to_sketch(img)
                filename = f"captured_{counter}_sketch.png"
                cv2.imwrite(filename, sketch_img)
                print("Sketch Image Captured")

            counter += 1
            capture_done = True
            countdown_active = False


    
    if fingers not in (
        [1,0,0,0,0],
        [1,1,0,0,0],
        [0,1,1,0,0],
        [0,1,1,1,0]
    ):
        capture_done = False

    return capture_done, counter, countdown_active, countdown_start



capture_done = False
img_counter = 0

countdown_active = False
countdown_start = 0
countdown_time = 3



while True:

    success, img = cap.read()
    hands, img = detector.findHands(img, draw=False)

    if hands:

        hand = hands[0]
        lmlist = hand['lmList']
        x,y,w,h = hand['bbox']

        distancecm = calculate_distance(lmlist)
        color = get_color(distancecm)

        capture_done, img_counter, countdown_active, countdown_start = capture_if_thumb(
            hand,
            img,
            capture_done,
            img_counter,
            countdown_active,
            countdown_start,
            countdown_time
        )

        fingers = detector.fingersUp(hand)

        if fingers == [1,0,0,0,0]:
            cvzone.putTextRect(img,"MODE: SHARP",(20,60),scale=2)

        elif fingers == [1,1,0,0,0]:
            cvzone.putTextRect(img,"MODE: B&W",(20,60),scale=2)

        elif fingers == [0,1,1,0,0]:
            cvzone.putTextRect(img,"MODE: CARTOON",(20,60),scale=2)

        elif fingers == [0,1,1,1,0]:
            cvzone.putTextRect(img,"MODE: SKETCH",(20,60),scale=2)

        cv2.rectangle(img,(x,y),(x+w,y+h),color,3)
        cvzone.putTextRect(img,f'{distancecm} cm',(x+5,y-10))

    cv2.imshow("image", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Closing...")
        break


cap.release()
cv2.destroyAllWindows()