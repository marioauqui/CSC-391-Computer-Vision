import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# Load the original image
# ----------------------------
img_path = '/Users/marioauqui/Downloads/Sword_cat.jpg'
orig = cv.imread(img_path)
assert orig is not None, "File could not be read, check the path!"

# Convert to RGB for Matplotlib
orig_rgb = cv.cvtColor(orig, cv.COLOR_BGR2RGB)

# ----------------------------
# Apply a series of geometric transformations
# ----------------------------

# 1. Scaling (scale 0.5)
resized = cv.resize(orig, None, fx=0.5, fy=0.5, interpolation=cv.INTER_AREA)

# 2. Rotation 90 degrees
# ----------------------------
# Extract height (rows) and width (cols) from the resized image shape.
(h, w) = resized.shape[:2]

# Compute the center point (x, y) to rotate around. We use integer
# division to get pixel coordinates. Here `center = (x_center, y_center)`
# where x corresponds to column index (width) and y to row index (height).
center = (w // 2, h // 2)

# Create the 2x3 affine rotation matrix for rotating about `center`.
# The function signature is getRotationMatrix2D(center, angle_degrees, scale).
# Positive angle values rotate counter-clockwise. scale=1.0 keeps original
matrix = cv.getRotationMatrix2D(center, 90, 1.0)

# Apply the affine transformation (rotation) to the image. warpAffine
# takes the source image, the 2x3 transform matrix, and the desired
# output image size as (width, height). Here we reuse the original
# (w, h) so the rotated image fits into the same-sized canvas.
rotated = cv.warpAffine(resized, matrix, (w, h))

# 3. Translation (shift right 50px, down 30px)
# ----------------------------
M_translate = np.float32([[1, 0, 50], [0, 1, 30]])
translated = cv.warpAffine(rotated, M_translate, (rotated.shape[1], rotated.shape[0]))


# ----------------------------
# 4. Affine transformation
# ----------------------------
rows, cols, ch = translated.shape
pts1 = np.float32([[50,50], [200,50], [50,200]])
pts2 = np.float32([[10,100], [200,50], [100,250]])
M_affine = cv.getAffineTransform(pts1, pts2)
affine_transformed = cv.warpAffine(translated, M_affine, (cols, rows))

# ----------------------------
# 5. Perspective transformation
# ----------------------------
pts1_p = np.float32([[50,50], [cols-50,50], [50,rows-50], [cols-50,rows-50]])
pts2_p = np.float32([[0,0], [cols-100,50], [50,rows-50], [cols-50,rows-100]])
M_persp = cv.getPerspectiveTransform(pts1_p, pts2_p)
perspective_transformed = cv.warpPerspective(affine_transformed, M_persp, (cols, rows))

# ----------------------------
# Reverse-engineered transformations (only resize, rotate, translate)
# ----------------------------

# Reverse translation
M_inv_translate = np.float32([[1, 0, -50], [0, 1, -30]])
rev_translated = cv.warpAffine(translated, M_inv_translate, (translated.shape[1], translated.shape[0]))

# Reverse rotation
matrix_inv = cv.getRotationMatrix2D(center, -90, 1.0)
rev_rotated = cv.warpAffine(rev_translated, matrix_inv, (rev_translated.shape[1], rev_translated.shape[0]))

# Resize back to original
rev_resized = cv.resize(rev_rotated, (orig.shape[1], orig.shape[0]), interpolation=cv.INTER_CUBIC)

# Convert final images to RGB for Matplotlib
transformed_rgb = cv.cvtColor(perspective_transformed, cv.COLOR_BGR2RGB)
reversed_rgb = cv.cvtColor(rev_resized, cv.COLOR_BGR2RGB)

# ----------------------------
# Display original, transformed, reversed
# ----------------------------
plt.figure(figsize=(18,6))
plt.subplot(1,3,1)
plt.imshow(orig_rgb)
plt.title("Original")
plt.axis('off')

plt.subplot(1,3,2)
plt.imshow(transformed_rgb)
plt.title("Transformed (All 5)")
plt.axis('off')

plt.subplot(1,3,3)
plt.imshow(reversed_rgb)
plt.title("Reversed-engineered")
plt.axis('off')

# --- ADD THIS LINE TO SAVE THE PLOT ---
# This will save the entire figure as a PNG file in your 'images' folder.
plt.savefig('images/transformations_plot.png')

# This line now displays the plot after it has been saved.
plt.show()

# ----------------------------
# Print transformations applied
# ----------------------------
print("Transformations applied in order:")
# ... (rest of your print statements)