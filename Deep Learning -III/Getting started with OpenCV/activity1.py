#**OpenCV Basics**

#Importing Libraries

# opencv library
import cv2
# google takes the image and displays it
from google.colab.patches import cv2_imshow
# for matrics manipulation
import numpy as np

#Changing Image's Color Profiles

import cv2
from google.colab import files

# Upload image
uploaded = files.upload()
filename = list(uploaded.keys())[0]

# Read the image
image = cv2.imread(filename)

# Display image
from google.colab.patches import cv2_imshow
cv2_imshow(image)

# Print dimensions
print(image.shape)

# Convert color image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2_imshow(gray_image)

print(gray_image.shape)

# Convert color image to HSV
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
cv2_imshow(hsv_image)

print(hsv_image.shape)

#Edge Detection

# canny image is edge detected image
# it takes gray image as an argument
canny_image = cv2.Canny(gray_image, 150, 200) # 150 and 200 are the size of filter
# cv2_imshow(canny_image)

# Erosion (use to reduce noice of the image)
kernel = np.ones((1, 1), np.uint8) # small window or matrix
erode_image = cv2.erode(canny_image, kernel, iterations = 1)
# cv2_imshow(erode_image)

# Dilation
kernel1 = np.ones((5, 5), np.uint8)
dilate_image = cv2.dilate(canny_image, kernel1, iterations=1)
# cv2_imshow(dilate_image)

# displaying all three images in one row
hori_display = np.concatenate((canny_image, erode_image, dilate_image), axis=1)
cv2_imshow(hori_display)

#Image Manipulation

import cv2
import numpy as np
from google.colab import files
from google.colab.patches import cv2_imshow

# Upload image
uploaded = files.upload()
filename = list(uploaded.keys())[0]

# Read noisy image
image = cv2.imread(filename)

# Make sure image is in the correct format
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

# Denoise image
denoise_image = cv2.fastNlMeansDenoisingColored(
    image, None, 20, 20, 7, 15
)

# Display original and denoised images
hori_display = np.concatenate((image, denoise_image), axis=1)
cv2_imshow(hori_display)