
# ==========================================
# PROJECT: MULTIPLE COLOR DETECTION USING OPENCV
# ==========================================

# 1. Install and import necessary libraries

#!pip install -q gdown

import cv2
import numpy as np
import gdown
from google.colab.patches import cv2_imshow


# 2. Import image from Google Drive

file_id = "1dVVlRwD0fUXOIVJ0TBmNKqvRgcbrW-pb"

url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "color_image.jpg", quiet=False)


# 3. Read the image

image = cv2.imread("color_image.jpg")

if image is None:
    print("Error: Image could not be loaded!")

else:

    print("Original Image:")
    cv2_imshow(image)


    # 4. Convert BGR image into HSV image

    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


    # 5. Specify the range of colors

    # Range for RED color
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([10, 255, 255])

    # Range for BLUE color
    lower_blue = np.array([100, 100, 100])
    upper_blue = np.array([130, 255, 255])


    # 6. Create masks for both colors

    red_mask = cv2.inRange(
        hsv_image,
        lower_red,
        upper_red
    )

    blue_mask = cv2.inRange(
        hsv_image,
        lower_blue,
        upper_blue
    )


    # 7. Combine both masks

    combined_mask = cv2.bitwise_or(
        red_mask,
        blue_mask
    )


    # 8. Extract both colors from the original image

    result = cv2.bitwise_and(
        image,
        image,
        mask=combined_mask
    )


    # 9. Display the masks and final result

    print("Red Color Mask:")
    cv2_imshow(red_mask)

    print("Blue Color Mask:")
    cv2_imshow(blue_mask)

    print("Combined Mask:")
    cv2_imshow(combined_mask)

    print("Final Result - Detected Colors:")
    cv2_imshow(result)


    # 10. Comment about the image

    # The program detects red and blue colors simultaneously
    # using HSV color ranges.
    # The combined mask identifies both colors.
    # All other areas appear black in the final result.

    print("Multiple Color Detection Completed Successfully!")
