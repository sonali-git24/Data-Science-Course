
# ==========================================
# PROJECT: MULTIPLE FACE DETECTION USING OPENCV
# ==========================================

# 1. Install and import necessary libraries

#!pip install -q gdown

import cv2
import numpy as np
import gdown

from google.colab.patches import cv2_imshow


# ==========================================
# 2. Import image from Google Drive
# ==========================================

image_file_id = "1w7oz3fzSCyuJcLNVTHJBrUdFN9X8GzqF"

image_url = f"https://drive.google.com/uc?id={image_file_id}"

gdown.download(image_url, "group_image.jpg", quiet=False)


# ==========================================
# 3. Import Haar Cascade Classifier
# ==========================================

cascade_file_id = "19UFfBsG8l5z6QztkTenLVi6Ubhktgw1G"

cascade_url = f"https://drive.google.com/uc?id={cascade_file_id}"

gdown.download(cascade_url, "haarcascade_frontalface_default.xml", quiet=False)


# ==========================================
# 4. Load Haar Cascade Classifier
# ==========================================

face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    raise Exception("Error: Haar Cascade file could not be loaded!")


# ==========================================
# 5. Read the Image
# ==========================================

image = cv2.imread("group_image.jpg")

if image is None:
    raise Exception("Error: Image could not be loaded!")

print("Original Image:")
cv2_imshow(image)


# ==========================================
# 6. Convert BGR Image into Grayscale
# ==========================================

gray_image = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2GRAY
)

print("Grayscale Image:")
cv2_imshow(gray_image)


# ==========================================
# 7. Detect Multiple Faces
# ==========================================

faces = face_cascade.detectMultiScale(
    gray_image,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)


# ==========================================
# 8. Print Pixel Locations of Faces
# ==========================================

print("Detected Face Locations:")

for i, (x, y, w, h) in enumerate(faces):

    print("Face", i + 1)
    print("X coordinate:", x)
    print("Y coordinate:", y)
    print("Width:", w)
    print("Height:", h)

    # Display the grayscale pixel values of the face region
    face_region = gray_image[y:y+h, x:x+w]

    print("Face Region Pixel Values:")
    print(face_region)
    print("--------------------------------")


# ==========================================
# 9. Draw Rectangles Around Detected Faces
# ==========================================

for (x, y, w, h) in faces:

    cv2.rectangle(
        image,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        3
    )


# ==========================================
# 10. Display Final Image
# ==========================================

print("Multiple Faces Detected:")

cv2_imshow(image)


# ==========================================
# 11. Comment About the Image
# ==========================================

# The program detects multiple faces in a group image
# using the Haar Cascade Classifier.
# It converts the image into grayscale and identifies
# the pixel locations of different faces.
# Green rectangles are drawn around all detected faces.

print("Multiple Face Detection Completed Successfully!")
print("Total Faces Detected:", len(faces))
