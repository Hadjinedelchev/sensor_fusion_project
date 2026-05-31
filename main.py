# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt

from simulation import generate_ground_truth, simulate_accelerometer, simulate_gyroscope
from filters import ComplementaryFilter

def main():
    # dt: Time step in seconds (e.g., 0.01 is 100 Hz sampling rate).
    dt = 0.01  
    # np.arange(0, 10, dt): Run simulation for 10 seconds.
    t = np.arange(0, 10, dt)  
    n = len(t)

    true_angle, true_rate = generate_ground_truth(t)
    accel_angle = simulate_accelerometer(true_angle)
    gyro_rate = simulate_gyroscope(true_rate)

    fused_history = np.zeros(n)
    gyro_only_history = np.zeros(n)
    
    fused_history[0] = accel_angle[0]
    gyro_only_history[0] = true_angle[0]

    cf_filter = ComplementaryFilter(alpha=0.98, initial_angle=accel_angle[0])

    for i in range(1, n):
        gyro_only_history[i] = gyro_only_history[i-1] + gyro_rate[i] * dt
        fused_history[i] = cf_filter.update(accel_angle[i], gyro_rate[i], dt)

    plt.figure(figsize=(14, 7))
    
    plt.plot(t, true_angle, 'k--', label='Ground Truth Angle', linewidth=2.5)
    plt.plot(t, accel_angle, 'r-', alpha=0.35, label='Accelerometer Only (High-Frequency Noise)')
    plt.plot(t, gyro_only_history, 'b-', alpha=0.7, label='Gyroscope Only (Accumulated Drift)')
    plt.plot(t, fused_history, '#0EA5A4', label='Sensor Fusion (Complementary Filter)', linewidth=2.5)

    plt.title('Sensor Fusion Performance Demonstration', fontsize=14, pad=15)
    plt.xlabel('Time (seconds)', fontsize=12)
    plt.ylabel('Angle (degrees)', fontsize=12)
    plt.legend(loc='upper left', fontsize=11)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    
    plt.savefig('sensor_fusion_proof.png', dpi=300)
    plt.show()

if __name__ == '__main__':
    main()