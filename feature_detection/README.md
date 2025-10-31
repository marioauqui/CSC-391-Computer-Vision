# CSC 391 – Feature Detection (SIFT)

**Author:** Mario Auqui  
**Repository:** `CSC-391-Computer-Vision/feature_detection`

This project explores image feature detection using **SIFT (Scale-Invariant Feature Transform)** in OpenCV.  
All work is in `code.ipynb`, divided into four parts:

1. Blob Detection
2. Tuning Performance
3. Descriptors
4. Feature Matching

---

## Part 1: Blob Detection

**Goal:** Detect and visualize scale-invariant blobs.

- Used `cv2.SIFT_create()` and `sift.detect()` on a grayscale image.
- Tuned parameters like `contrastThreshold`, `edgeThreshold`, and `sigma`.
- Visualized keypoints with circles sized by blob scale.

**Output:** `images/sift_keypoints_result.jpg`

**Key Insight:**  
Larger circles represent bigger structures; smaller circles capture fine details.  
Confirms SIFT’s ability to detect features across multiple scales.

---

## Part 2: Tuning Performance

**Goal:** Understand how SIFT thresholds affect detection.

- Tested different `contrastThreshold` and `edgeThreshold` values.
- Compared results side by side.

**Findings:**

- Lower `contrastThreshold` → more keypoints but more noise.
- Higher `contrastThreshold` → fewer, cleaner features.
- Lower `edgeThreshold` → more detections near edges, some false positives.
- Tuning helps balance detail and stability.

---

## Part 3: Descriptors

**Goal:** Learn how SIFT describes image patches as numerical vectors.

- Computed descriptors using `sift.compute(image, keypoints)`.
- Each keypoint produces a 128-dimensional vector (16 regions × 8 orientations).
- Visualized one descriptor as a 4×4 grid of histograms.

**Key Insight:**  
Descriptors encode gradient directions and magnitudes,  
making them robust to lighting, scale, and rotation changes.

---

## Part 4: Feature Matching

**Goal:** Match SIFT features between original and transformed images.

- Created a rotated and scaled version of `example-image.jpg`.
- Computed descriptors for both images.
- Used `cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)` for matching.
- Visualized the top 50 matches with connecting lines.

**Key Insight:**  
SIFT correctly matches most features despite rotation and scaling,  
demonstrating strong invariance and reliability.

---

## Summary of Deliverables

| Deliverable               | File / Output                      |
| ------------------------- | ---------------------------------- |
| Keypoints (Part 1)        | `images/sift_keypoints_result.jpg` |
| Threshold tuning (Part 2) | Displayed in `code.ipynb`          |
| Descriptor grid (Part 3)  | 4×4 histogram visualization        |
| Feature matches (Part 4)  | Shown in notebook                  |
| Full explanation          | `feature_detection/README.md`      |

---

## Final Notes

SIFT provides a reliable method for detecting, describing, and matching image features  
that remain consistent across scale, rotation, and lighting variations.  
By tuning thresholds and analyzing descriptors, this project demonstrates  
how SIFT achieves stable, transformation-invariant feature matching.
