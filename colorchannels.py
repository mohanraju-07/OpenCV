import cv2 as cv
import numpy as np 

img = cv.imread('photos/image.png')

resize = cv.resize(img,(750,400))
cv.imshow("img",resize)

blank = np.zeros(resize.shape[:2],dtype="uint8")

b,g,r = cv.split(resize)
blue = cv.merge([b,blank,blank])
green = cv.merge([blank,g,blank])
red = cv.merge([blank,blank,r])

cv.imshow("blue",blue)
cv.imshow("green",green)
cv.imshow("red",red)

cv.waitKey(0)
