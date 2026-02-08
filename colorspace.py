import cv2 as cv

img = cv.imread('photos/tiger.jfif')
cv.imshow("img",img)

hsv = cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("hsv",hsv)

cv.waitKey(0)