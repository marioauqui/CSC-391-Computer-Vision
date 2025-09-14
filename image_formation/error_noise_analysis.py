import numpy as np
import matplotlib.pyplot as plt
import traceback

# --- 1. DEFINE GLOBAL PARAMETERS ---
# Signal Parameters
AMPLITUDE = 1.0
FREQUENCY = 4               # Signal frequency (Hz)
DURATION = 1                # Signal duration (seconds)
SAMPLING_RATE_ANALOG = 2000 # High rate to simulate a continuous "analog" signal
SAMPLING_RATE_DIGITAL = 40  # Lower rate for the actual digital sampling
BIT_DEPTH = 4               # Bit depth for quantization (2^4 = 16 levels)

# Noise Parameters
NOISE_MEAN = 0.0
NOISE_STD_DEV = 0.1         # Standard deviation factor for the noise level

# --- 2. DEFINE NOISE FUNCTION ---
def add_Gaussian_noise(signal, mean, std_factor):
    """Adds Gaussian noise to a signal."""
    # Calculate the signal's peak-to-peak magnitude.
    magnitude = np.max(signal) - np.min(signal)

    # Generate noise where the standard deviation is scaled by the signal's magnitude.
    # This makes the noise level proportional to the signal's dynamic range.
    noise = np.random.normal(mean, std_factor * magnitude, len(signal))
    return signal + noise

# --- 3. DEFINE QUANTIZATION FUNCTION ---
def quantize(signal, bit_depth):
    """Quantizes a signal to a specified bit depth."""
    # 1. Calculate the number of discrete levels.
    num_levels = 2**bit_depth
    min_val, max_val = np.min(signal), np.max(signal)

    # 2. Calculate the voltage step for each quantization level.
    step_size = (max_val - min_val) / (num_levels - 1)

    # 3. Normalize to [0, num_levels-1] and round to the nearest integer level.
    quantized_levels = np.round((signal - min_val) / step_size)

    # 4. Scale the integer levels back to the signal's original amplitude range.
    return min_val + quantized_levels * step_size

# --- 4. MAIN SCRIPT EXECUTION ---
if __name__ == "__main__":
    try:
        # A. Signal Generation
        # -------------------
        # Create a time vector and a clean "analog" sine wave.
        t_analog = np.linspace(0, DURATION, int(DURATION * SAMPLING_RATE_ANALOG), endpoint=False)
        original_signal_analog = AMPLITUDE * np.sin(2 * np.pi * FREQUENCY * t_analog)

        # B. Noise Corruption
        # -------------------
        # Add random Gaussian noise to the clean signal.
        noisy_signal_analog = add_Gaussian_noise(original_signal_analog, NOISE_MEAN, NOISE_STD_DEV)

        # C. Digital Conversion (Sampling & Quantization)
        # -----------------------------------------------
        # Create the time vector for the discrete digital samples.
        t_digital = np.linspace(0, DURATION, int(DURATION * SAMPLING_RATE_DIGITAL), endpoint=False)

        # Sample both the original and noisy signals at the digital rate.
        # np.interp finds the value of the analog signal at each digital time point.
        original_signal_sampled = np.interp(t_digital, t_analog, original_signal_analog)
        noisy_signal_sampled = np.interp(t_digital, t_analog, noisy_signal_analog)

        # Quantize the noisy sampled signal to create the final digital output.
        final_digital_signal = quantize(noisy_signal_sampled, BIT_DEPTH)

        # D. Error Analysis
        # -----------------
        # The error is the difference between the IDEAL sampled signal and the
        # FINAL noisy, quantized signal.
        mse = np.mean((original_signal_sampled - final_digital_signal)**2)
        rmse = np.sqrt(mse)
        
        # Calculate PSNR, which compares the max signal power to the noise power (MSE).
        signal_magnitude = np.max(original_signal_analog) - np.min(original_signal_analog)
        if mse == 0:
            psnr = float('inf')  # No error means infinite PSNR.
        else:
            psnr = 10 * np.log10(signal_magnitude**2 / mse)

       # E. Print and Plot Results
        # -------------------------
        print("--- Noise and Error Analysis Results ---")
        print(f"Mean Square Error (MSE):       {mse:.6f}")
        print(f"Root Mean Square Error (RMSE): {rmse:.6f}")
        print(f"Peak Signal-to-Noise (PSNR):   {psnr:.2f} dB")
        
        # Create a plot to visualize all signals.
        plt.figure(figsize=(15, 7))
        plt.plot(t_analog, original_signal_analog, 'b-', label='Original Signal', alpha=0.7)
        plt.plot(t_analog, noisy_signal_analog, 'g-', label='Noisy Signal (Analog)', alpha=0.3)
        plt.step(t_digital, final_digital_signal, 'r.-', where='mid', label=f'Final Digital Signal ({BIT_DEPTH}-bit)')
        
        plt.title('Signal Processing: Noise and Quantization Effects')
        plt.xlabel('Time (s)')
        plt.ylabel('Amplitude')
        plt.legend()
        plt.grid(True)
        
        # --- ADD THIS LINE TO SAVE THE PLOT ---
        plt.savefig('images/noise_error_analysis_plot.png')
        
        plt.show()

    except Exception as e:
        print(f"An error occurred: {e}")
        traceback.print_exc()