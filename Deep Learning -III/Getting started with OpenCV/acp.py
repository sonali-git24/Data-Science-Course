
# ==========================================
# OPEN CV BASICS
# ==========================================

# 1. Importing Libraries

import cv2
import numpy as np
from google.colab import files
from google.colab.patches import cv2_imshow


# ==========================================
# 2. UPLOAD AND READ IMAGE
# ==========================================

# Upload image
uploaded = files.upload()

# Get uploaded image filename
filename = list(uploaded.keys())[0]

# Read the image
image = cv2.imread(filename)

# Check if image is loaded successfully
if image is None:
    print("Error: Could not load image!")

else:

    # Display original image
    print("Original Image:")
    cv2_imshow(image)

    # Print image dimensions
    print("Original Image Dimensions:")
    print(image.shape)


    # ==========================================
    # 3. CHANGING IMAGE COLOR PROFILES
    # ==========================================

    # Convert color image into grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    print("Grayscale Image:")
    cv2_imshow(gray_image)

    print("Grayscale Image Dimensions:")
    print(gray_image.shape)


    # Convert color image into HSV
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    print("HSV Image:")
    cv2_imshow(hsv_image)

    print("HSV Image Dimensions:")
    print(hsv_image.shape)


    # ==========================================
    # 4. EDGE DETECTION
    # ==========================================

    # Apply Canny Edge Detection
    canny_image = cv2.Canny(gray_image, 150, 200)

    print("Canny Edge Detection:")
    cv2_imshow(canny_image)


    # ==========================================
    # 5. EROSION
    # ==========================================

    # Create a kernel
    kernel = np.ones((3, 3), np.uint8)

    # Apply erosion
    erode_image = cv2.erode(
        canny_image,
        kernel,
        iterations=1
    )

    print("Erosion Image:")
    cv2_imshow(erode_image)


    # ==========================================
    # 6. DILATION
    # ==========================================

    # Create another kernel
    kernel1 = np.ones((5, 5), np.uint8)

    # Apply dilation
    dilate_image = cv2.dilate(
        canny_image,
        kernel1,
        iterations=1
    )

    print("Dilation Image:")
    cv2_imshow(dilate_image)


    # Display Canny, Erosion and Dilation images horizontally
    hori_display = np.concatenate(
        (canny_image, erode_image, dilate_image),
        axis=1
    )

    print("Canny | Erosion | Dilation")
    cv2_imshow(hori_display)


    # ==========================================
    # 7. IMAGE MANIPULATION - DENOISING
    # ==========================================

    # Apply image denoising
    denoise_image = cv2.fastNlMeansDenoisingColored(
        image,
        None,
        20,
        20,
        7,
        15
    )

    print("Denoised Image:")
    cv2_imshow(denoise_image)


    # Display original and denoised images horizontally
    hori_display2 = np.concatenate(
        (image, denoise_image),
        axis=1
    )

    print("Original Image | Denoised Image")
    cv2_imshow(hori_display2)


    # ==========================================
    # 8. END OF PROGRAM
    # ==========================================

    print("OpenCV Basics Completed Successfully!")
