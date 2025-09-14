import numpy as np
import matplotlib.pyplot as plt

# --- 1. SETUP GLOBAL PARAMETERS ---
signal_freq = 5.0       # Signal frequency (Hz)
duration = 2            # Signal duration (seconds)
sampling_freq = 8       # Sampling rate (Hz) - Note: This is below the Nyquist rate of 10 Hz.
num_bits = 3            # Bit depth for quantization
min_signal = -1         # Expected minimum amplitude of the signal
max_signal = 1          # Expected maximum amplitude of the signal

# --- 2. DEFINE SIGNAL FUNCTION ---
def original_signal(t):
    """Generates a sinusoidal signal for a given time t."""
    return np.sin(2 * np.pi * signal_freq * t)

# --- 3. GENERATE "ANALOG" SIGNAL ---
# Create a high-resolution time vector to simulate a continuous analog signal.
t_continuous = np.linspace(0, duration, 1000, endpoint=False)
analog_signal = original_signal(t_continuous)

# --- 4. SAMPLE THE ANALOG SIGNAL ---
# Create discrete time points based on the sampling frequency.
n_samples = int(sampling_freq * duration)
t_sampled = np.linspace(0, duration, n_samples, endpoint=False)

# Get the signal's value at each discrete sample point.
sampled_signal = original_signal(t_sampled)

# --- 5. QUANTIZE THE SAMPLED SIGNAL ---
# 1. Calculate the number of discrete levels available for the given bit depth.
# For 3 bits, this is 2^3 = 8 levels.
num_levels = 2**num_bits

# 2. Normalize the signal to the range [0, 1] and then scale it to the
# integer levels available (e.g., 0, 1, 2, ..., 7 for 3 bits).
q_s = np.round(((sampled_signal - min_signal) /
               (max_signal - min_signal)) * (num_levels - 1))

# 3. Scale the integer levels back to the signal's original amplitude range
# to get the final quantized values.
q_v = min_signal + q_s * (max_signal - min_signal) / (num_levels - 1)

# --- 6. PLOT ALL THREE SIGNALS ---
plt.figure(figsize=(12, 7))

# 1. Plot the original "analog" signal as a continuous line.
plt.plot(t_continuous, analog_signal, 'b-', label='Continuous Signal')

# 2. Plot the discrete sample points.
plt.stem(t_sampled, sampled_signal, 'go', basefmt=" ",
         label=f'Sampled at {sampling_freq} Hz')

# 3. Plot the final quantized signal as a staircase to show the discrete levels.
plt.step(t_sampled, q_v, where='post',
         label=f'Quantized Signal ({num_bits} bits)',
         color='r', linestyle='--')

# --- 7. FORMAT PLOT ---
plt.title('Signal Sampling and Quantization')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

# --- ADD THIS LINE TO SAVE THE PLOT ---
plt.savefig('images/sampling_quantization_plot.png')

plt.show()