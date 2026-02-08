import cv2 as cv 

img = cv.imread('photos/image.png')

resize = cv.resize(img,(750,400))
cv.imshow("img",resize)

grey = cv.cvtColor(resize,cv.COLOR_BGR2GRAY)
cv.imshow("grey",grey)
'''

blur = cv.GaussianBlur(grey,(3,3),cv.BORDER_DEFAULT)
canny = cv.Canny(blur,125,175)
cv.imshow("canny",canny)
contours,_ = cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_NONE)

print(len(contours))
'''
# another method , thresholding

ret , thres = cv.threshold(grey,125,255,cv.THRESH_BINARY)
cv.imshow("thresh",thres)
contours,_ = cv.findContours(thres,cv.RETR_LIST,cv.CHAIN_APPROX_NONE)

print(len(contours))

cv.waitKey(0) 