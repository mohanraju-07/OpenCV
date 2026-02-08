import cv2 as cv
import numpy as np

# blank img 
blank = np.zeros((500,500,3),dtype='uint8')

blank[200:300,300:400] = 100,100,100

#rectangle

cv.rectangle(blank,(100,100),(200,200),(50,100,150),thickness=2)

cv.putText(blank,"bye",(blank.shape[1]//2,blank.shape[0]//2),cv.FONT_HERSHEY_PLAIN,1.0,(0,0,255),thickness=2)
cv.imshow("new",blank)

img = cv.imread('photos/lion and tiger.jfif')
cv.rectangle(img,(0,0),(50,50),(100,100,150),thickness=2)


cv.imshow('img',img)
cv.waitKey(0)