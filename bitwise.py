import cv2 as cv
import numpy as np 

blank = np.zeros((300,300),dtype='uint8')

rect = cv.rectangle(blank.copy(),(20,20),(280,280),255,-1)

cir = cv.circle(blank.copy(),(150,150),150,255,-1)

cv.imshow("rect",rect)
cv.imshow('circle',cir)

#bitwise and 
bitwiseAnd= cv.bitwise_and(rect,cir)
cv.imshow("and",bitwiseAnd)

#bitwise or
bitwiseor = cv.bitwise_or(rect,cir)
cv.imshow("or",bitwiseor)

#bitwisenot
bitwisenot= cv.bitwise_not(rect,cir)
#cv.imshow("not",bitwisenot)

#bitwisexor
bitwisexor= cv.bitwise_xor(rect,cir)
cv.imshow("xor",bitwisexor)

cv.waitKey(0)