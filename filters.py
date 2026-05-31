class ComplementaryFilter:
    def __init__(self, alpha=0.98, initial_angle=0.0):
        # alpha: Weight coefficient. Higher (closer to 1.0) trusts gyro more (slower reaction, less noise).
        # Lower trusts accelerometer more (faster reaction to tilt, but more sensitive to vibration/noise).
        self.alpha = alpha
        self.current_angle = initial_angle

    def update(self, accel_angle, gyro_rate, dt):
        gyro_part = self.current_angle + gyro_rate * dt
        accel_part = accel_angle
        
        self.current_angle = self.alpha * gyro_part + (1 - self.alpha) * accel_part
        return self.current_angle