import cv2 as cv 

img = cv.imread('photos/group.webp')
grey = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("img",grey)

cascade = cv.CascadeClassifier('haarCascade.xml')
faces_rect = cascade.detectMultiScale(grey,scaleFactor=1.1,minNeighbors=3)
print(len(faces_rect))

for(x,y,w,h) in faces_rect :
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=2)

cv.imshow("imges",img)
cv.waitKey(0)