#importing libraries

#!pip install opencv-contrib-python==4.13.0.92

import cv2
from google.colab import files
from google.colab.patches import cv2_imshow

#Cascade Classifier

# cascade classifier for face detection
uploaded = files.upload()
filename = list(uploaded.keys())[0]

face_cascade = cv2.CascadeClassifier(filename)

print("Cascade classifier loaded successfully")

#Reading and displaying image

#> Add blockquote



uploaded = files.upload()
filename = list(uploaded.keys())[0]

img = cv2.imread(filename)
cv2_imshow(img)

#Grayscale Image

# Cascade classifier takes only grayscale image
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2_imshow(gray_img)

#pixel values where the face is located

face = face_cascade.detectMultiScale(gray_img, 1.3, 5)
print(face) # prints coordinates where the face exist

#Draw a rectangle on the detected face

for(x, y, w, h) in face:
  cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)  # green color rectangle with thickness of 3

cv2_imshow(img)