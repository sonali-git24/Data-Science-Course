
# ==========================================
# PROJECT: FUNNY MIRROR EFFECT USING OPENCV
# ==========================================

# 1. Install necessary libraries

#!pip install -q vcam gdown


# 2. Import necessary libraries

import cv2
import numpy as np
import math
import gdown

from vcam import vcam, meshGen
from google.colab.patches import cv2_imshow


# ==========================================
# 3. Import Image from Google Drive
# ==========================================

file_id = "1p_au5P-i9TIeOMDQpmxqTFJEJHZA8maG"

url = f"https://drive.google.com/uc?id={file_id}"

gdown.download(url, "minions.jpg", quiet=False)


# ==========================================
# 4. Read the Image
# ==========================================

img = cv2.imread("minions.jpg")

if img is None:
    raise Exception("Error: Image could not be loaded!")

print("Original Minions Image:")
cv2_imshow(img)


# ==========================================
# 5. Get Image Height and Width
# ==========================================

H, W = img.shape[:2]

print("Image Height:", H)
print("Image Width:", W)


# ==========================================
# 6. Create a Virtual Camera Object
# ==========================================

c1 = vcam(H=H, W=W)


# ==========================================
# 7. Create a Surface Object
# ==========================================

plane = meshGen(H, W)


# ==========================================
# 8. Apply Sine Function to Create
#    Funny Mirror Effect
# ==========================================

plane.Z += 20 * np.sin(
    2 * np.pi * ((plane.X - plane.W / 4.0) / plane.W)
) + 20 * np.sin(
    2 * np.pi * ((plane.Y - plane.H / 4.0) / plane.H)
)


# ==========================================
# 9. Generate 3D Points of the Surface
# ==========================================

pts3d = plane.getPlane()


# ==========================================
# 10. Project 3D Points into 2D Points
# ==========================================

pts2d = c1.project(pts3d)


# ==========================================
# 11. Generate Mapping Coordinates
# ==========================================

map_x, map_y = c1.getMaps(pts2d)


# ==========================================
# 12. Apply Image Remapping
# ==========================================

output = cv2.remap(
    img,
    map_x,
    map_y,
    interpolation=cv2.INTER_LINEAR
)


# ==========================================
# 13. Display the Funny Mirror Image
# ==========================================

print("Funny Mirror Image:")
cv2_imshow(output)


# Display original and funny mirror images together
combined_image = np.hstack((img, output))

print("Original Image | Funny Mirror Image:")
cv2_imshow(combined_image)


# ==========================================
# 14. Comment About the Image
# ==========================================

# The program creates a funny mirror effect on the
# Minions image using OpenCV and the sine function.
# It creates a virtual camera and a 3D surface.
# The sine function changes the surface coordinates,
# which distorts the original image and creates
# a funny mirror effect.

print("Funny Mirror Effect Created Successfully!")
