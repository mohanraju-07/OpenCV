import cv2 as cv

img = cv.imread('photos/tiger.jfif')

def rescale(frame, scale=1.75):
    width = int(frame.shape[0] *scale)
    height = int(frame.shape[1] * scale)

    dimensions = (width,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

frame_resized = rescale(img)
cv.imshow('frame_resized',frame_resized)
cv.imshow("img",img)
cv.waitKey(0)

capture = cv.VideoCapture('videos/forest.mp4')

while True:
    isTrue,frame = capture.read()
    frame_resized = rescale(frame)
    cv.imshow('rescaled',frame_resized)
    if cv.waitKey(20) & 0Xff == ord('d'):
        break

capture.release()
cv.destroyAllWindows()