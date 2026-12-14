
# ==========================================
# PROJECT: CREATING COLORFUL SHAPES USING OPENCV
# ==========================================

# 1. Import necessary libraries

import cv2
import numpy as np


# 2. Initialize the image using NumPy array

# Create a blank white image of size 500x700
image = np.ones((500, 700, 3), dtype=np.uint8) * 255


# 3. Draw a Circle

# cv2.circle(image, center, radius, color, thickness)
# Color is given in BGR format

cv2.circle(image, (150, 200), 70, (0, 0, 255), -1)


# 4. Draw a Rectangle

# cv2.rectangle(image, top_left, bottom_right, color, thickness)

cv2.rectangle(image, (400, 130), (550, 270), (0, 255, 0), -1)


# 5. Draw a Line joining the Circle and Rectangle

# cv2.line(image, start_point, end_point, color, thickness)

cv2.line(image, (220, 200), (400, 200), (255, 0, 0), 5)


# 6. Put Text on the Image

# cv2.putText(image, text, position, font, font_size, color, thickness)

cv2.putText(
    image,
    "OpenCV Shapes",
    (180, 400),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (128, 0, 128),
    3
)


# 7. Display the Image

cv2.imshow("Colorful Shapes", image)

cv2.waitKey(0)
cv2.destroyAllWindows()


# 8. Comment about the Image

# The image contains a red circle, a green rectangle,
# a blue line connecting both shapes, and purple text.
