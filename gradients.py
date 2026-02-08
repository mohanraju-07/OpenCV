import cv2 as cv 
import numpy as np

image = cv.imread('photos/image.png')

img = cv.resize(image,((750,400)))
grey = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("img",grey)

#laplacian

lap = cv.Laplacian(grey,cv.CV_64F)
lap = np.uint8(np.absolute(lap))

cv.imshow('lap',lap)

#sobel

sobelx = cv.Sobel(grey,cv.CV_64F,1,0)
sobely = cv.Sobel(grey,cv.CV_64F,0,1)
cv.imshow('sobelx',sobelx)
cv.imshow('sobely',sobely)

cv.waitKey(0)