# Sensor Fusion (Complementary Filter) Simulation

A simple Python project demonstrating how a Complementary Filter merges accelerometer and gyroscope data to calculate a stable tilt angle.

It simulates a common robotics problem: high-frequency noise from the accelerometer and accumulated drift from the gyroscope, and shows how the filter combines them to get a clean, reliable angle estimate.

## File Structure

* **`filters.py`**: Implementation of the `ComplementaryFilter`. It uses a weight coefficient ($\alpha$) to combine short-term accurate gyroscope data with long-term accurate accelerometer data.
* **`simulation.py`**: Simulates the raw sensor data (adds high-frequency Gaussian noise to the accelerometer and a constant bias/drift to the gyroscope) alongside a smooth ground truth motion path.
* **`main.py`**: The entry point. Runs the simulation, feeds the noisy data to the complementary filter, and plots the results.
* **`requirements.txt`**: Standard dependencies (`numpy` and `matplotlib`).

## Setup and Running

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the simulation:
   ```bash
   python main.py
   ```

Running the script generates `sensor_fusion_proof.png` which shows the comparison between ground truth, raw sensors, and the fused output.

## Results

Below is the simulation output showing how the Complementary Filter effectively removes high-frequency noise from the accelerometer and drift from the gyroscope:

![Sensor Fusion Output](sensor_fusion_proof.png)
