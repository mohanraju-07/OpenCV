import cv2 as cv 
import numpy as np 

people = ['mahesh babu','ntr','pawan kalyan','prabhas']
haar_cascade = cv.CascadeClassifier('haarCascade.xml')

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.read('face_trained.yml')

img = cv.imread(r'C:\Users\user\openCV\test\ntrtest\1359459-jr-ntr.webp')

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("img",img)

#detecting 

face_rect = haar_cascade.detectMultiScale(gray,1.1,3)
for (x,y,w,h) in face_rect :
    face_roi = gray[y:y+h,x:x+w]

    label,confidence = face_recognizer.predict(face_roi)

    print(f'label ={people[label]} with confidence {confidence}')

    cv.putText(img,str(people[label]),(20,20),cv.FONT_HERSHEY_PLAIN,1.5,(0,255,0),thickness=2)
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)

cv.imshow('detected img',img)
cv.waitKey(0)