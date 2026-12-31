"""Practical app: process simulated sensor readings."""
import random


def generate_raw_readings(num_readings=20, max_value=100):
    """Generate readings, including some invalid ones (None or negative)."""
    readings = []
    for _ in range(num_readings):
        if random.random() > 0.1:                # 90% valid
            readings.append(random.uniform(0, max_value))
        elif random.random() > 0.5:
            readings.append(None)
        else:
            readings.append(random.uniform(-50, -1))
    return readings


def process_sensor_data(raw_data):
    """Filter invalid, square valid, return (sum, n_valid, n_squared)."""
    valid_readings = list(filter(lambda r: r is not None and r >= 0, raw_data))
    squared_readings = list(map(lambda r: r**2, valid_readings))
    total_sum = sum(squared_readings)
    return total_sum, len(valid_readings), len(squared_readings)


PROCESSING_THRESHOLD = 50000

if __name__ == "__main__":
    print("--- Sensor Data Processing Script ---")
    raw_sensor_data = generate_raw_readings(num_readings=30, max_value=150)
    print(f"\nGenerated {len(raw_sensor_data)} raw readings.")

    final_sum, num_valid, num_squared = process_sensor_data(raw_sensor_data)

    print("\nProcessing complete.")
    print(f"Number of valid readings found: {num_valid}")
    print(f"Number of readings squared: {num_squared}")
    print(f"Sum of squared valid readings: {final_sum:.2f}")

    if final_sum > PROCESSING_THRESHOLD:
        print(f"\nALERT: total ({final_sum:.2f}) exceeds threshold ({PROCESSING_THRESHOLD})!")
    else:
        print(f"\nTotal ({final_sum:.2f}) is within the acceptable range.")
