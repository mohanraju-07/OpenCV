import cv2 as cv 

img = cv.imread("photos/tiger.jfif")
grey = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("img",grey)
_,thres = cv.threshold(grey,120,255,cv.THRESH_BINARY)

cv.imshow("thres",thres)


cv.waitKey(0)