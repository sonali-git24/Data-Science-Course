
# ==========================================
# PROJECT: CHESSBOARD CORNER DETECTION USING OPENCV
# ==========================================

# 1. Install and import necessary libraries

#!pip install -q gdown

import cv2
import numpy as np
import gdown
from google.colab.patches import cv2_imshow


# 2. Import image from Google Drive

file_id = "1NYDh-UvJ2ugNu3oPyvcUc2b-XmWoDqT5"

url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "chessboard.jpg", quiet=False)


# 3. Read the image

image = cv2.imread("chessboard.jpg")

if image is None:
    print("Error: Image could not be loaded!")

else:

    # Display original image
    print("Original Chessboard Image:")
    cv2_imshow(image)


    # 4. Convert BGR image into Grayscale

    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    print("Grayscale Image:")
    cv2_imshow(gray_image)


    # 5. Change array data type to float32

    gray_image = np.float32(gray_image)


    # 6. Apply Harris Corner Detection

    corner_response = cv2.cornerHarris(
        gray_image,
        2,       # Block size
        3,       # Aperture parameter
        0.04     # Harris detector free parameter
    )


    # 7. Dilate the corner points

    corner_response = cv2.dilate(
        corner_response,
        None
    )


    # 8. Highlight detected corners on the original image

    image[corner_response > 0.01 * corner_response.max()] = [0, 0, 255]


    # 9. Display the final image

    print("Chessboard Corners Detected:")
    cv2_imshow(image)


    # 10. Comment about the image

    # The program uses Harris Corner Detection to identify
    # corners in the chessboard image.
    # The detected corners are highlighted in red color.
    # Dilation makes the detected corner points more visible.

    print("Chessboard Corner Detection Completed Successfully!")
