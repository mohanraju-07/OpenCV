import cv2 as cv

img = cv.imread('photos/tiger.jfif')

cv.imshow('img',img)
print(img.shape)

cv.waitKey(0)

capture = cv.VideoCapture('videos/forest.mp4')

while True:
    isTrue,frame = capture.read()
    cv.imshow('video',frame)
    if cv.waitKey(20) & 0Xff == ord('d'):
        break

capture.release()
cv.destroyAllWindows()

