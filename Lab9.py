import numpy as np

# Function 1: Read values from a file into an array
# This function reads numerical values from a text file and stores them in a NumPy array.
def read_values_from_file(filename):
    data = np.loadtxt(filename)
    return data
values = read_values_from_file(r"C:\Users\2464054\Downloads\values.txt")
print(values)

# Function 2: Read Oscillatory Wave Data and Compute Statistics
# This function reads a file containing wave data with length and amplitude values into a NumPy array.
# It also computes the mean and maximum amplitude.
def read_oscillatory_wave_data(filename):
    try:
        data = np.loadtxt(filename)
    except Exception as e:
        raise IOError(f"Could not read file {filename}: {e}")

    # Ensure data is two-dimensional (n_rows, n_cols)
    if data.ndim == 1:
        # Single row of data, ensure it has two columns
        if data.size == 2:
            data = data.reshape(1, 2)
        else:
            raise ValueError(f"Unexpected data shape in {filename}: {data.shape}")

    # Expecting two columns: length and amplitude
    if data.shape[1] < 2:
        raise ValueError(f"Expected at least two columns (length, amplitude) in {filename}")

    amplitudes = data[:, 1]
    mean_amplitude = float(np.mean(amplitudes))
    max_amplitude = float(np.max(amplitudes))

    return data, mean_amplitude, max_amplitude

# Function 3: Read Standing Wave Data and Compute Wave Speed
# This function reads a file containing standing wave data with length and tension values into a NumPy array.
# It also computes the wave speed using v = sqrt(T/μ), where μ = mass per unit length (assumed to be 1 for simplicity).
def read_standing_wave_data(filename):
    return np.array([]), 0
