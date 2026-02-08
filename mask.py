import cv2 as cv 
import numpy as np 

img = cv.imread('photos/image.png')

resize = cv.resize(img,(750,400))
blank = np.zeros((resize.shape[:2]),dtype="uint8")
print(resize.shape)

mask1 = cv.circle(blank,(400,120),50,255,-1)

masked = cv.bitwise_and(resize,resize,mask=mask1)


cv.imshow("img",resize)
cv.imshow("masked",masked)


cv.waitKey(0)
