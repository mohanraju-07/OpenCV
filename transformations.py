import cv2 as cv
import numpy as np

img = cv.imread('photos/tiger.jfif')

#resize = cv.resize(img,(1000,700))
#cv.imshow("img",resize)

#translation

def translate(img,x,y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

translated = translate(img,-50,-10)
#cv.imshow("img",translated)

#rotation

def rotate(img,rotAngle,rotpoint=None):
    (height,width) = img.shape[:2]
    if rotpoint is None:
        rotpoint = (width//2,height//2)
    
    rotmat = cv.getRotationMatrix2D(rotpoint,rotAngle,1.0)
    dimensions = (width,height)
    return cv.warpAffine(img,rotmat,dimensions)

rotated = rotate(img,-45)

rotatedd = rotate(rotated,-275)
#cv.imshow("img",rotatedd)

#flip
flip = cv.flip(img,-1)
cv.imshow("img",flip)
print(img.shape)
#crop
crop = img[20:150,10:160]
cv.imshow("crop",crop)
cv.waitKey(0)
