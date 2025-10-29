#!/usr/bin/env python3
"""
Quick demo of the color sensor data logger system
Generates sample data and shows how the CSV output looks
"""

from datetime import datetime
import csv
import random
import os


def create_demo_csv():
    """Create a demo CSV file with sample color sensor data"""
    
    print("Creating demo color sensor data...")
    
    # Create logs directory if it doesn't exist
    os.makedirs('logs', exist_ok=True)
    
    # Generate demo data
    filename = f"logs/demo_color_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Timestamp', 'Data'])
        
        print("\nGenerating sample data:")
        print("-" * 60)
        
        # Normal readings
        for i in range(10):
            r = random.randint(0, 255)
            g = random.randint(0, 255)
            b = random.randint(0, 255)
            lux = random.uniform(0, 1000)
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            data = f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
            
            writer.writerow([timestamp, data])
            print(f"[{i+1}] {timestamp} - {data}")
        
        # Extreme values
        extremes = [
            (0, 0, 0), "BLACK",
            (255, 255, 255), "WHITE",
            (255, 0, 0), "PURE RED",
            (0, 255, 0), "PURE GREEN",
            (0, 0, 255), "PURE BLUE",
            (255, 255, 0), "YELLOW",
            (255, 0, 255), "MAGENTA",
            (0, 255, 255), "CYAN",
        ]
        
        print("\nExtreme test values:")
        print("-" * 60)
        
        for i in range(0, len(extremes), 2):
            r, g, b = extremes[i]
            color_name = extremes[i+1]
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            data = f"R:{r} G:{g} B:{b} Lux:{random.uniform(0, 1000):.2f} [{color_name}]"
            
            writer.writerow([timestamp, data])
            print(f"{timestamp} - {data}")
        
        # Different formats
        print("\nMixed data formats:")
        print("-" * 60)
        
        formats = [
            ("CSV", lambda r, g, b: f"{r},{g},{b}"),
            ("JSON", lambda r, g, b: f'{{"r":{r},"g":{g},"b":{b}}}'),
            ("Plain", lambda r, g, b: f"R:{r} G:{g} B:{b}"),
        ]
        
        for i, (fmt, func) in enumerate(formats):
            r = random.randint(0, 255)
            g = random.randint(0, 255)
            b = random.randint(0, 255)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            data = func(r, g, b) + f" [{fmt} format]"
            
            writer.writerow([timestamp, data])
            print(f"{timestamp} - {data}")
        
        # Boundary test values
        print("\nBoundary test values:")
        print("-" * 60)
        
        boundaries = [
            (0, 0, 0), "Min value",
            (1, 1, 1), "Near min",
            (128, 128, 128), "Middle gray",
            (254, 254, 254), "Near max",
            (255, 255, 255), "Max value",
        ]
        
        for i in range(0, len(boundaries), 2):
            r, g, b = boundaries[i]
            desc = boundaries[i+1]
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            data = f"R:{r} G:{g} B:{b} Lux:{random.uniform(0, 1000):.2f} [{desc}]"
            
            writer.writerow([timestamp, data])
            print(f"{timestamp} - {data}")
    
    print("\n" + "=" * 60)
    print(f"Demo CSV file created: {filename}")
    print("=" * 60)
    print(f"\nTotal entries: {10 + 4 + 3 + 2 + 2}")  # Count of all entries
    print("\nThis demonstrates the type of data that would be logged")
    print("from a real color sensor connected via USB serial port.")
    
    return filename


def show_sample_output():
    """Show what the output would look like"""
    print("\n" + "=" * 60)
    print("SAMPLE SERIAL LOGGER OUTPUT")
    print("=" * 60)
    print("\nThis is what the logged data would look like in CSV format:\n")
    
    sample_data = [
        ("2024-01-15 10:30:45.123456", "R:255 G:128 B:64 Lux:500.50"),
        ("2024-01-15 10:30:46.234567", "R:0 G:0 B:0 Lux:0.01 [BLACK]"),
        ("2024-01-15 10:30:47.345678", "255,255,255,1000.00 [WHITE - CSV format]"),
        ("2024-01-15 10:30:48.456789", '{"r":255,"g":0,"b":0,"lux":450.00} [JSON - PURE RED]'),
        ("2024-01-15 10:30:49.567890", "R:128 G:128 B:128 Lux:256.78 [MIDDLE GRAY]"),
    ]
    
    print("Timestamp,Data")
    for timestamp, data in sample_data:
        print(f"{timestamp},{data}")
    
    print("\n" + "=" * 60)


def main():
    print("=" * 60)
    print("COLOR SENSOR DATA LOGGER - DEMO")
    print("=" * 60)
    
    choice = input("\nOptions:\n1. Create demo CSV file\n2. Show sample output\n3. Both\n\nYour choice (1-3): ")
    
    if choice in ['1', '3']:
        create_demo_csv()
    
    if choice in ['2', '3']:
        show_sample_output()
    
    print("\n" + "=" * 60)
    print("Next steps:")
    print("1. Review the generated CSV file in the 'logs' directory")
    print("2. Run 'python test_color_sensor.py --generate' for more test data")
    print("3. Read TEST_GUIDE.md for comprehensive testing instructions")
    print("4. Use 'python serial_logger.py COM3' to start logging real data")
    print("=" * 60)


if __name__ == "__main__":
    main()
