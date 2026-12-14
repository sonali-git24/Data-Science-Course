#importing libraries

import cv2
from google.colab import files
from google.colab.patches import cv2_imshow
import numpy as np

##Reading and displaying image

uploaded = files.upload()
filename = list(uploaded.keys())[0]

img = cv2.imread(filename)
cv2_imshow(img)

#Grayscale Image

gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2_imshow(gray_img)

#Threshold Function

# treshold function takes the grayscale image and convert it into black and white
# light->black, dark->white
ret, thresh = cv2.threshold(gray_img,50,255,1)
cv2_imshow(thresh)

#Finding Contours

# find contours function go the image and find all the contours to differentiate balck and white in image
contours,h = cv2.findContours(thresh,1,2)

for cnt in contours:
  # function able to identify the points to define our shape.
  approx = cv2.approxPolyDP(cnt,0.01*cv2.arcLength(cnt,True),True)
  n = len(approx)
  if n==6:
    # this is a hexagon
    print("We have a hexagon here")
    cv2.drawContours(img,[cnt],0,255,10) # this is for boundary of shape
  elif n==3:
    # this is a triangle
    print("We found a triangle")
    cv2.drawContours(img,[cnt],0,(0,255,0),3)
  elif n>9:
    # this is a circle
    print("We found a circle")
    cv2.drawContours(img,[cnt],0,(0,255,255),3)
  elif n==4:
    # this is a Square
    print("We found a square")
    cv2.drawContours(img,[cnt],0,(255,255,0),3)
cv2_imshow(img)