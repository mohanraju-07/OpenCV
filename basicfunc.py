import cv2 as cv

img = cv.imread('photos/tiger.jfif')
cv.imshow("img",img)

#grayscale

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#cv.imshow('grey',gray)

# blur
blur = cv.GaussianBlur(img,(3,3),cv.BORDER_DEFAULT)
#cv.imshow("blur",blur)

# eedge cascading
canny= cv.Canny(blur,125,175)
cv.imshow("edge",canny)
cv.waitKey(0)