import numpy as np
import matplotlib.pyplot as plt

# --- 1. DEFINE THIN LENS FUNCTION ---
def thin_lens_zi(f, z_o):
    """Calculates image distance z_i using the thin lens equation."""
    # Ignore division by zero errors that occur when z_o = f.
    with np.errstate(divide='ignore', invalid='ignore'):
        return 1 / ((1 / f) - (1 / z_o))

# --- 2. SETUP PLOT PARAMETERS ---
# Focal lengths for different lenses to be plotted (in mm).
f_values = [3, 9, 50, 200]

# Create a dense range of object distances to test (in mm).
# A step of 0.25 gives us 4 points per mm for a smooth curve.
z_o_range = np.arange(1.0, 10001.0, 0.25)

# --- 3. GENERATE AND PLOT DATA ---
# Create the figure and axes for the plot.
fig, ax = plt.subplots(figsize=(12, 8))

# Loop through each focal length to calculate and plot its curve.
for f in f_values:
    # Calculate the image distance for the entire range of object distances.
    z_i = thin_lens_zi(f, z_o_range)

    # --- Filter data for log-log plot ---
    # Log plots cannot display negative or infinite values. A real image
    # only forms when z_o > f, so we create a mask to select only this data.
    mask = z_o_range > f
    
    # Plot z_i vs. z_o for the valid data points.
    # We capture the returned 'line' object to get its color for the asymptote.
    line, = ax.loglog(z_o_range[mask], z_i[mask], label=f'f = {f} mm')

    # Add a vertical dashed line at z_o = f to show the asymptote.
    # We use the line's color to make the asymptote match its curve.
    ax.axvline(x=f, color=line.get_color(), linestyle='--', alpha=0.8)

# --- 4. FORMAT PLOT ---
ax.set_title('Image Distance vs. Object Distance for Various Focal Lengths')
ax.set_xlabel('Object Distance $z_o$ (mm) [log scale]')
ax.set_ylabel('Image Distance $z_i$ (mm) [log scale]')

# A log scale's lower limit cannot be zero, so we start at a small positive number.
ax.set_ylim(1, 3000)

ax.legend()
ax.grid(True, which='both', linestyle='--', linewidth=0.5)

# --- ADD THIS LINE TO SAVE THE PLOT ---
plt.savefig('images/thin_lens_plot.png')

plt.show()

import numpy as np
import matplotlib.pyplot as plt

# --- 1. DEFINE APERTURE DIAMETER FUNCTION ---
def get_aperture_diameter(focal_length, f_number):
    """Returns the aperture diameter D = f / N."""
    return focal_length / f_number

# --- 2. SETUP DATA AND PARAMETERS ---
# Create a continuous range of focal lengths for plotting smooth lines.
focal_lengths = np.linspace(10, 650, 500)

# Define the standard f-numbers we want to visualize as curves.
f_numbers = [1.4, 1.8, 2.8, 4.0, 5.6, 8.0]

# Create a dictionary of real-world lens examples (focal length, f-number).
lenses_data = {
    '24mm f/1.4': (24, 1.4),
    '50mm f/1.8': (50, 1.8),
    '70mm f/2.8': (70, 2.8),
    '200mm f/2.8': (200, 2.8),
    '400mm f/2.8': (400, 2.8),
    '600mm f/4.0': (600, 4.0)
}
# Extract the data into lists for plotting.
lens_f = [val[0] for val in lenses_data.values()]
lens_D = [get_aperture_diameter(val[0], val[1]) for val in lenses_data.values()]

# --- 3. CREATE AND POPULATE PLOT ---
fig, ax = plt.subplots(figsize=(11, 7))

# 1. Plot a separate line for each f-number.
for N in f_numbers:
    diameters = get_aperture_diameter(focal_lengths, N)
    ax.plot(focal_lengths, diameters, label=f'f/{N}')

# 2. Plot the specific real-world lenses as scatter points.
ax.scatter(lens_f, lens_D, color='red', zorder=5, s=60, label='Example Lenses')

# --- 4. FORMAT PLOT ---
ax.set_title('Aperture Diameter vs. Focal Length', fontsize=16)
ax.set_xlabel('Focal Length (f) [mm]')
ax.set_ylabel('Required Aperture Diameter (D) [mm]')
ax.legend()
ax.grid(True, linestyle='--', alpha=0.7)
ax.set_xlim(0, 650)
ax.set_ylim(0, 160)

# Add the governing formula directly onto the plot for context.
ax.text(350, 20, r'$D = \frac{f}{N}$', fontsize=22, 
        bbox=dict(facecolor='white', alpha=0.8, edgecolor='gray'))

# --- ADD THIS LINE TO SAVE THE PLOT ---
plt.savefig('images/aperture_diameter_plot.png')

plt.show()