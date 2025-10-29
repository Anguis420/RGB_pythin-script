#!/usr/bin/env python3
"""
Test script for color sensor data logging
Simulates color sensor data with various test cases including extremes
"""

import random
import time
import csv
import argparse
from datetime import datetime
from typing import Generator, Tuple


class ColorSensorSimulator:
    """Simulates color sensor data output"""
    
    def __init__(self):
        self.base_timestamp = datetime.now()
    
    def generate_normal_rgb(self) -> Tuple[int, int, int]:
        """Generate normal RGB values (0-255)"""
        return (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
    
    def generate_extreme_rgb(self) -> Tuple[int, int, int]:
        """Generate extreme RGB values"""
        extremes = [
            (0, 0, 0),           # Pure black
            (255, 255, 255),     # Pure white
            (255, 0, 0),         # Pure red
            (0, 255, 0),         # Pure green
            (0, 0, 255),         # Pure blue
            (255, 255, 0),       # Yellow
            (255, 0, 255),       # Magenta
            (0, 255, 255),       # Cyan
            (128, 128, 128),     # Middle gray
            (254, 254, 254),     # Near white
            (1, 1, 1),           # Near black
        ]
        return random.choice(extremes)
    
    def generate_boundary_values(self) -> Tuple[int, int, int]:
        """Generate boundary test values"""
        boundaries = [
            (0, 0, 0),           # Min boundary
            (255, 255, 255),     # Max boundary
            (0, 128, 255),       # Mixed boundaries
            (255, 128, 0),       # Mixed boundaries
            (128, 0, 255),       # Mixed boundaries
        ]
        return random.choice(boundaries)
    
    def generate_rapid_values(self) -> Tuple[int, int, int]:
        """Generate rapidly changing values"""
        return (
            random.randint(0, 100),
            random.randint(100, 200),
            random.randint(200, 255)
        )
    
    def format_as_csv_line(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format RGB values as CSV-like data"""
        if lux is not None:
            return f"{r},{g},{b},{lux:.2f}"
        return f"{r},{g},{b}"
    
    def format_as_json_like(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format as JSON-like data"""
        if lux is not None:
            return f'{{"r":{r},"g":{g},"b":{b},"lux":{lux:.2f}}}'
        return f'{{"r":{r},"g":{g},"b":{b}}}'
    
    def format_as_plain(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format as plain text"""
        if lux is not None:
            return f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
        return f"R:{r} G:{g} B:{b}"


class TestCaseRunner:
    """Runs various test cases for the serial logger"""
    
    def __init__(self, simulator: ColorSensorSimulator):
        self.simulator = simulator
        self.test_results = []
    
    def test_normal_operation(self, duration: int = 10, interval: float = 1.0):
        """Test normal color sensor operation"""
        print("\n=== Test 1: Normal Operation ===")
        print(f"Generating normal RGB data for {duration} seconds...")
        
        data_lines = []
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_normal_rgb()
            line = self.simulator.format_as_plain(r, g, b)
            data_lines.append(line)
            print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'Normal Operation',
            'lines': len(data_lines),
            'data': data_lines[:5]  # First 5 lines
        })
        return data_lines
    
    def test_extreme_values(self, duration: int = 5, interval: float = 0.5):
        """Test extreme RGB values"""
        print("\n=== Test 2: Extreme Values ===")
        print(f"Generating extreme RGB data for {duration} seconds...")
        
        data_lines = []
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_extreme_rgb()
            line = self.simulator.format_as_plain(r, g, b)
            data_lines.append(line)
            print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'Extreme Values',
            'lines': len(data_lines),
            'data': data_lines[:5]
        })
        return data_lines
    
    def test_boundary_values(self, duration: int = 5, interval: float = 0.3):
        """Test boundary RGB values"""
        print("\n=== Test 3: Boundary Values ===")
        print(f"Generating boundary test data for {duration} seconds...")
        
        data_lines = []
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_boundary_values()
            line = self.simulator.format_as_plain(r, g, b, random.uniform(0.01, 1000))
            data_lines.append(line)
            print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'Boundary Values',
            'lines': len(data_lines),
            'data': data_lines[:5]
        })
        return data_lines
    
    def test_rapid_updates(self, duration: int = 3, interval: float = 0.1):
        """Test rapid data updates"""
        print("\n=== Test 4: Rapid Updates ===")
        print(f"Generating rapid data updates for {duration} seconds...")
        
        data_lines = []
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_rapid_values()
            line = self.simulator.format_as_csv_line(r, g, b, random.uniform(0, 100))
            data_lines.append(line)
            if count % 10 == 0:
                print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'Rapid Updates',
            'lines': len(data_lines),
            'data': data_lines[:5]
        })
        return data_lines
    
    def test_json_format(self, duration: int = 5, interval: float = 0.8):
        """Test JSON-like format"""
        print("\n=== Test 5: JSON Format ===")
        print(f"Generating JSON-like data for {duration} seconds...")
        
        data_lines = []
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_normal_rgb()
            line = self.simulator.format_as_json_like(r, g, b, random.uniform(0, 500))
            data_lines.append(line)
            print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'JSON Format',
            'lines': len(data_lines),
            'data': data_lines[:5]
        })
        return data_lines
    
    def test_mixed_formats(self, duration: int = 10, interval: float = 1.0):
        """Test mixed data formats"""
        print("\n=== Test 6: Mixed Formats ===")
        print(f"Generating mixed format data for {duration} seconds...")
        
        data_lines = []
        formats = ['plain', 'csv', 'json']
        end_time = time.time() + duration
        count = 0
        
        while time.time() < end_time:
            r, g, b = self.simulator.generate_normal_rgb()
            lux = random.uniform(0, 1000)
            fmt = random.choice(formats)
            
            if fmt == 'plain':
                line = self.simulator.format_as_plain(r, g, b, lux)
            elif fmt == 'csv':
                line = self.simulator.format_as_csv_line(r, g, b, lux)
            else:
                line = self.simulator.format_as_json_like(r, g, b, lux)
            
            data_lines.append(line)
            print(f"[{count + 1}] {line}")
            count += 1
            time.sleep(interval)
        
        self.test_results.append({
            'test': 'Mixed Formats',
            'lines': len(data_lines),
            'data': data_lines[:5]
        })
        return data_lines
    
    def save_test_results(self, filename: str = 'test_results.csv'):
        """Save test results to CSV"""
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Test Case', 'Lines Generated', 'Sample Data'])
            for result in self.test_results:
                sample = ' | '.join(result['data'][:3])
                writer.writerow([result['test'], result['lines'], sample])
        print(f"\nTest results saved to: {filename}")


def run_comprehensive_tests():
    """Run all test cases"""
    simulator = ColorSensorSimulator()
    runner = TestCaseRunner(simulator)
    
    print("=" * 60)
    print("COLOR SENSOR DATA LOGGER TEST SUITE")
    print("=" * 60)
    
    # Run all tests
    runner.test_normal_operation(duration=10, interval=1.0)
    runner.test_extreme_values(duration=5, interval=0.5)
    runner.test_boundary_values(duration=5, interval=0.3)
    runner.test_rapid_updates(duration=3, interval=0.1)
    runner.test_json_format(duration=5, interval=0.8)
    runner.test_mixed_formats(duration=10, interval=1.0)
    
    # Save results
    runner.save_test_results()
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    for result in runner.test_results:
        print(f"{result['test']}: {result['lines']} lines generated")
    print("=" * 60)


def generate_test_csv():
    """Generate a test CSV file with color sensor data"""
    print("\nGenerating test CSV file...")
    
    simulator = ColorSensorSimulator()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"test_color_data_{timestamp}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Timestamp', 'R', 'G', 'B', 'Lux', 'Format'])
        
        for i in range(100):
            r, g, b = simulator.generate_normal_rgb()
            lux = random.uniform(0, 1000)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
            
            # Mix of normal and extreme values
            if i % 10 == 0:
                r, g, b = simulator.generate_extreme_rgb()
            
            format_type = random.choice(['plain', 'csv', 'json'])
            if format_type == 'plain':
                data = f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
            elif format_type == 'csv':
                data = f"{r},{g},{b},{lux:.2f}"
            else:
                data = f'{{"r":{r},"g":{g},"b":{b},"lux":{lux:.2f}}}'
            
            writer.writerow([timestamp, r, g, b, f"{lux:.2f}", format_type])
    
    print(f"Test CSV file generated: {filename}")
    return filename


def main():
    parser = argparse.ArgumentParser(
        description='Test suite for color sensor data logging',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python test_color_sensor.py                 # Run comprehensive tests
  python test_color_sensor.py --generate      # Generate test CSV file
  python test_color_sensor.py --normal        # Run only normal operation test
  python test_color_sensor.py --extreme       # Run only extreme values test
  python test_color_sensor.py --rapid         # Run only rapid updates test
        """
    )
    
    parser.add_argument('--generate', action='store_true', 
                        help='Generate a test CSV file')
    parser.add_argument('--normal', action='store_true',
                        help='Run only normal operation test')
    parser.add_argument('--extreme', action='store_true',
                        help='Run only extreme values test')
    parser.add_argument('--rapid', action='store_true',
                        help='Run only rapid updates test')
    
    args = parser.parse_args()
    
    simulator = ColorSensorSimulator()
    runner = TestCaseRunner(simulator)
    
    if args.generate:
        generate_test_csv()
    elif args.normal:
        runner.test_normal_operation(duration=20, interval=1.0)
        runner.save_test_results('test_normal.csv')
    elif args.extreme:
        runner.test_extreme_values(duration=10, interval=0.5)
        runner.save_test_results('test_extreme.csv')
    elif args.rapid:
        runner.test_rapid_updates(duration=5, interval=0.1)
        runner.save_test_results('test_rapid.csv')
    else:
        run_comprehensive_tests()


if __name__ == "__main__":
    main()
