import cv2 as cv
import matplotlib.pyplot as plt 
import numpy as np 

img = cv.imread('photos/image.png')

resize = cv.resize(img,(750,400))
cv.imshow("img",resize)

blank = np.zeros((resize.shape[:2]),dtype="uint8")


grey = cv.cvtColor(resize,cv.COLOR_BGR2GRAY)

circle = cv.circle(blank,(400,250),50,255,-1)

masked = cv.bitwise_and(grey,grey,mask=circle)
cv.imshow("mask",masked)


hist = cv.calcHist([grey],[0],masked,[256],[0,256])
plt.figure()
plt.plot(hist)
plt.xlim([0,256])
plt.show()

# color histogram 
colors = ('b','g','r')
for i, col in enumerate(colors):
    hist =cv.calcHist([resize],[i],None,[256],[0,256])
    plt.plot(hist)
    plt.xlim(0,256)

plt.show()

cv.waitKey(0)