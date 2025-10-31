# CSC-391 Computer Vision: Assignment 1

by Mario Auqui

## Project Overview

This repository contains four exercises exploring fundamental concepts in computer vision and signal processing. The scripts demonstrate:

1.  Applying and reversing 2D geometric transformations on an image.
2.  Visualizing the thin lens law and the relationship between f-number and aperture.
3.  Simulating analog-to-digital signal conversion through sampling and quantization.
4.  Analyzing the effects of noise on a signal using standard error metrics.

---

## Exercise 1: Reverse Engineering 2D Transformations

**Script:** `python3 image_formation/geometric_transforms.py`

### Goal

The objective was to apply a sequence of geometric transformations (scaling, rotation, translation, etc.) to an image and then attempt to reverse the process to restore the original image.

### Implementation

A source image was subjected to five sequential transformations using OpenCV:

1.  **Scaling:** The image was resized to 50% of its original dimensions.
2.  **Rotation:** The scaled image was rotated 90 degrees counter-clockwise.
3.  **Translation:** The rotated image was shifted 50 pixels to the right and 30 pixels down.
4.  **Affine Transform:** A shear-like distortion was applied by mapping three points to new locations.
5.  **Perspective Transform:** A "keystoning" effect was applied by mapping four points.

A reverse-engineering process was then applied, undoing the first three steps (Translation, Rotation, and Scaling) in reverse order.

### Results & Reflection

The output shows the original, the fully transformed, and the partially reversed image.

![Transformations Plot](images/transformations_plot.png)

A key takeaway is that **geometric transformations can lead to irreversible data loss**. The "Reversed-engineered" image is not identical to the original for two reasons:

- **Interpolation:** Every transformation, especially resizing and rotation, involves interpolation, which averages pixel values. This process is not perfectly reversible and results in a slight blurring or loss of quality.
- **Incomplete Reversal:** Only the first three transformations were reversed. The complex affine and perspective distortions were not undone, leaving their effects in the final reversed image.

---

## Exercise 2: Thin Lens Law and F-Number Plots

**Script:** `python3 image_formation/lens_aperture_params.py`

### Goal

This exercise visualizes two key principles of optics: the relationship between object/image distance (Thin Lens Law) and the relationship between a lens's focal length, f-number, and physical aperture diameter.

### Implementation

Two separate plots were generated:

1.  **Thin Lens Plot:** Using the formula `$z_i = 1 / (1/f - 1/z_o)$`, the image distance (`$z_i$`) was plotted against the object distance (`$z_o$`) on a log-log scale for four common focal lengths.
2.  **Aperture Plot:** Using the formula `$D = f / N$`, the required aperture diameter (`$D$`) was plotted against focal length (`$f$`) for several standard f-numbers. Data points from real-world lenses were overlaid to ground the theory.

### Results & Reflection

The plots effectively visualize complex optical principles.

The **thin lens plot** clearly shows that as an object moves far away from a lens, the focused image forms closer and closer to the lens's focal point.

![Image Distance vs. Object Distance Plot](images/thin_lens_plot.png)

The **aperture plot** illustrates the engineering challenge of "fast" telephoto lenses. To maintain a wide aperture (low f-number) at a long focal length, the physical diameter of the lens must be very large, making them heavy and expensive.

![Aperture Diameter vs. Focal Length Plot](images/aperture_diameter_plot.png)

---

## Exercise 3: Sampling and Quantization

**Script:** `python3 image_formation/sampling_quantization.py`

### Goal

To demonstrate how a continuous analog signal is converted into a digital signal, and to observe the errors introduced by this process.

### Implementation

A 5 Hz sine wave was generated to represent an analog signal. It was then digitized using two steps:

1.  **Sampling:** The signal was sampled at 8 Hz, which is below the required Nyquist rate.
2.  **Quantization:** The amplitude of each sample was rounded to one of 8 discrete levels (3-bit resolution).

### Results & Reflection

The resulting plot clearly shows the original analog wave, the discrete sample points, and the final blocky quantized signal.

![Signal Sampling and Quantization Plot](images/sampling_quantization_plot.png)

The key reflection is on the two types of conversion error:

- **Sampling Error (Aliasing):** Because the 8 Hz sampling rate is below the 10 Hz Nyquist rate for a 5 Hz signal, the sampled points do not accurately represent the original wave's frequency. This demonstrates the critical importance of the **Nyquist-Shannon sampling theorem**.
- **Quantization Error:** The "stair-step" shape of the final signal shows the rounding error introduced by mapping a continuous range of values to a finite number of levels. This error can be reduced by increasing the bit depth.

---

## Exercise 4: Noise and Error Analysis

**Script:** `python3 image_formation/error_noise_analysis.py`

### Goal

To simulate the effect of real-world noise on a signal and to quantify the resulting degradation using standard error metrics.

### Implementation

Random Gaussian noise was added to the clean sine wave from the previous exercise. This new "noisy" signal was then sampled and quantized using a 4-bit resolution. Finally, the Mean Square Error (MSE), Root Mean Square Error (RMSE), and Peak Signal-to-Noise Ratio (PSNR) were calculated by comparing the ideal digital signal to the final noisy, quantized signal.

### Results & Reflection

The plot visualizes how the noise corrupts the original signal. The error metrics provide a quantitative score for this degradation.

![Signal Processing with Noise and Quantization](images/noise_error_analysis_plot.png)

**Error Metrics:**
