import cv2
import time
import imutils 

##INITIALIZING THE WEB CAMERA
cam=cv2.VideoCapture(0)
time.sleep(1)

##SETTING THE FRAME AND AREA
first_frame=None
area=500

## RUNNING WHILE LOOP TO CHECK WHETHER THE OBJECT IS MOVING OR NOT
while True:
    ret,img=cam.read()
    ret, img = cam.read()
    if not ret:
        break
    text="OBJECT MOVEMENT NOT FOUND"
    resize=imutils.resize(img,width=900)
    gray_img=cv2.cvtColor(resize,cv2.COLOR_BGR2GRAY)
    smoothen=cv2.GaussianBlur(gray_img,(19,19),0)
    if first_frame is None:
        first_frame=smoothen
        continue
    img_diff=cv2.absdiff(first_frame,smoothen)
    threshold=cv2.threshold(img_diff,25,255,cv2.THRESH_BINARY)[1]
    threshold=cv2.dilate(threshold,None,iterations=2)
    cnts = cv2.findContours(threshold.copy(), cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cnts=imutils.grab_contours(cnts)
    for c in cnts:
        if cv2.contourArea(c)<area:
            continue
        x,y,w,h=cv2.boundingRect(c)
        cv2.rectangle(resize,(x,y),(x+w,y+h),(0,255,0),4)
        text="OBJECT MOVEMENT FOUND"
    print(text)

    ##DISPLAYING THE TEXT
    cv2.putText(resize, text, (10, 20),cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)

    ##CREATING A VIDEO DISPLAYING OUTPUT
    cv2.imshow("VIDEO STREAM",resize)

    ##CREATING A KEY TO END THE VIDEO
    key=cv2.waitKey(1)
    if key==ord("e"):
        break
cam.release()
cv2.destroyAllWindows()
