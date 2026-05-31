# pyrefly: ignore [missing-import]
import numpy as np

def generate_ground_truth(t):
    # The multiplier 50 determines the peak tilt angle in degrees.
    true_angle = np.sin(t) * 50  
    true_rate = np.cos(t) * 50   
    return true_angle, true_rate

def simulate_accelerometer(true_angle, noise_std=10.0):
    np.random.seed(42)  
    # noise_std: High-frequency noise level. Increase to simulate higher vibration.
    noise = np.random.normal(0, noise_std, len(true_angle))
    return true_angle + noise

def simulate_gyroscope(true_rate, bias=5.0, noise_std=0.5):
    # bias: Constant sensor offset (deg/s). Higher values cause the gyro-only angle to drift faster.
    # noise_std: Gyroscope measurement noise.
    gyro_rate = true_rate + bias + np.random.normal(0, noise_std, len(true_rate))
    return gyro_rate
