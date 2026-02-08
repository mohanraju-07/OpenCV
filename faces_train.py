import cv2 as cv
import os 
import numpy as np 

people = []
for i in os.listdir(r'C:\Users\user\openCV\grouping'):
    people.append(i)

haar_cascade = cv.CascadeClassifier('haarCascade.xml')

dir = r'C:\Users\user\openCV\grouping'

photos = []
labels =[]
def train():
    for person in people:
        path = os.path.join(dir,person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path,img)

            img_array =cv.imread(img_path)
            gray = cv.cvtColor(img_array,cv.COLOR_BGR2GRAY)

            faces_rect = haar_cascade.detectMultiScale(gray,1.1,3)
            for(x,y,w,h) in faces_rect:
                faces_roi = gray[y:y+h,x:x+w]
                photos.append(faces_roi)
                labels.append(label)

train()
print("training done ")
print(len(photos))
print(len(labels))

# face recognizer 
face_recognizer = cv.face.LBPHFaceRecognizer_create()

photos = np.array(photos,dtype="object")
labels = np.array(labels)
# train 
face_recognizer.train(photos,labels)

face_recognizer.save('face_trained.yml')
np.save('photos.npy',photos)
np.save('labels.npy',labels)

