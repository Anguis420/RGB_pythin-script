#!/usr/bin/env python3
"""
Feed test color sensor data to a serial port for testing the serial logger
"""

import serial
import random
import time
import argparse
import sys
from datetime import datetime


class ColorSensorFeeder:
    """Feeds simulated color sensor data to a serial port"""
    
    def __init__(self, port, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.serial_conn = None
    
    def connect(self):
        """Connect to the serial port"""
        try:
            print(f"Connecting to {self.port} at {self.baudrate} baud...")
            self.serial_conn = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=1,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                bytesize=serial.EIGHTBITS
            )
            print(f"Connected successfully!")
            return True
        except serial.SerialException as e:
            print(f"Error connecting to serial port: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error: {e}")
            return False
    
    def send_data(self, data: str):
        """Send data to the serial port"""
        if not self.serial_conn or not self.serial_conn.is_open:
            print("Serial port is not open!")
            return False
        
        try:
            data_bytes = data.encode('utf-8') + b'\r\n'
            self.serial_conn.write(data_bytes)
            return True
        except Exception as e:
            print(f"Error sending data: {e}")
            return False
    
    def generate_rgb_normal(self) -> tuple:
        """Generate normal RGB values"""
        return (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
    
    def generate_rgb_extreme(self) -> tuple:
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
        ]
        return random.choice(extremes)
    
    def format_plain(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format as plain text"""
        if lux is not None:
            return f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
        return f"R:{r} G:{g} B:{b}"
    
    def format_csv(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format as CSV"""
        if lux is not None:
            return f"{r},{g},{b},{lux:.2f}"
        return f"{r},{g},{b}"
    
    def format_json(self, r: int, g: int, b: int, lux: float = None) -> str:
        """Format as JSON-like"""
        if lux is not None:
            return f'{{"r":{r},"g":{g},"b":{b},"lux":{lux:.2f}}}'
        return f'{{"r":{r},"g":{g},"b":{b}}}'
    
    def feed_normal(self, count: int = 20, interval: float = 1.0):
        """Feed normal color sensor data"""
        print(f"\nSending {count} normal readings...")
        for i in range(count):
            r, g, b = self.generate_rgb_normal()
            lux = random.uniform(0, 1000)
            data = self.format_plain(r, g, b, lux)
            self.send_data(data)
            print(f"[{i+1}/{count}] {data}")
            time.sleep(interval)
    
    def feed_extreme(self, count: int = 15, interval: float = 0.5):
        """Feed extreme color sensor data"""
        print(f"\nSending {count} extreme readings...")
        for i in range(count):
            r, g, b = self.generate_rgb_extreme()
            lux = random.uniform(0, 10000)
            data = self.format_plain(r, g, b, lux)
            self.send_data(data)
            print(f"[{i+1}/{count}] {data}")
            time.sleep(interval)
    
    def feed_rapid(self, count: int = 50, interval: float = 0.1):
        """Feed rapid color sensor data"""
        print(f"\nSending {count} rapid readings...")
        for i in range(count):
            r, g, b = self.generate_rgb_normal()
            lux = random.uniform(0, 1000)
            data = self.format_csv(r, g, b, lux)
            self.send_data(data)
            if i % 10 == 0 or i < 5:
                print(f"[{i+1}/{count}] {data}")
            time.sleep(interval)
    
    def feed_mixed(self, duration: int = 30, interval: float = 0.5):
        """Feed mixed format data for a duration"""
        print(f"\nSending mixed format data for {duration} seconds...")
        formats = ['plain', 'csv', 'json']
        count = 0
        end_time = time.time() + duration
        
        while time.time() < end_time:
            r, g, b = self.generate_rgb_normal()
            lux = random.uniform(0, 1000)
            fmt = random.choice(formats)
            
            if fmt == 'plain':
                data = self.format_plain(r, g, b, lux)
            elif fmt == 'csv':
                data = self.format_csv(r, g, b, lux)
            else:
                data = self.format_json(r, g, b, lux)
            
            self.send_data(data)
            if count % 5 == 0 or count < 5:
                print(f"[{count+1}] {data}")
            count += 1
            time.sleep(interval)
        
        print(f"Sent {count} readings in {duration} seconds")
    
    def feed_boundary(self, count: int = 20, interval: float = 0.3):
        """Feed boundary test values"""
        print(f"\nSending {count} boundary test readings...")
        boundaries = [
            (0, 0, 0),           # Min
            (255, 255, 255),     # Max
            (0, 128, 255),       # Mixed
            (255, 128, 0),       # Mixed
            (1, 1, 1),           # Near min
            (254, 254, 254),     # Near max
        ]
        
        for i in range(count):
            r, g, b = random.choice(boundaries)
            lux = random.uniform(0, 1000)
            data = self.format_plain(r, g, b, lux)
            self.send_data(data)
            print(f"[{i+1}/{count}] {data}")
            time.sleep(interval)
    
    def close(self):
        """Close serial connection"""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
            print("\nSerial port closed.")


def list_ports():
    """List available serial ports"""
    try:
        import serial.tools.list_ports
        ports = serial.tools.list_ports.comports()
        print("\nAvailable serial ports:")
        print("-" * 60)
        if not ports:
            print("No serial ports found.")
        else:
            for i, port in enumerate(ports, 1):
                print(f"{i}. {port.device}")
                print(f"   Description: {port.description}")
        print("-" * 60)
    except Exception as e:
        print(f"Error listing ports: {e}")


def main():
    parser = argparse.ArgumentParser(
        description='Feed test color sensor data to serial port',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python feed_test_data.py COM3                        # Run all tests on COM3
  python feed_test_data.py COM3 --normal               # Feed only normal data
  python feed_test_data.py COM3 --extreme              # Feed only extreme values
  python feed_test_data.py COM3 --rapid                # Feed rapid updates
  python feed_test_data.py COM3 --mixed --duration 60  # Mixed formats for 60s
  python feed_test_data.py --list                      # List available ports
        """
    )
    
    parser.add_argument('port', nargs='?', help='Serial port (e.g., COM3)')
    parser.add_argument('-b', '--baud', type=int, default=9600, 
                        help='Baud rate (default: 9600)')
    parser.add_argument('--normal', action='store_true',
                        help='Feed only normal color sensor data')
    parser.add_argument('--extreme', action='store_true',
                        help='Feed only extreme RGB values')
    parser.add_argument('--rapid', action='store_true',
                        help='Feed rapid data updates')
    parser.add_argument('--mixed', action='store_true',
                        help='Feed mixed format data')
    parser.add_argument('--boundary', action='store_true',
                        help='Feed boundary test values')
    parser.add_argument('--count', type=int, default=20,
                        help='Number of readings to send (default: 20)')
    parser.add_argument('--interval', type=float, default=1.0,
                        help='Interval between readings in seconds (default: 1.0)')
    parser.add_argument('--duration', type=int, default=30,
                        help='Duration for continuous feeding in seconds (default: 30)')
    parser.add_argument('--list', action='store_true',
                        help='List available serial ports')
    
    args = parser.parse_args()
    
    if args.list:
        list_ports()
        return
    
    if not args.port:
        print("Error: Serial port is required!")
        print("\nUse --list to see available ports")
        parser.print_help()
        sys.exit(1)
    
    # Create feeder
    feeder = ColorSensorFeeder(port=args.port, baudrate=args.baud)
    
    if not feeder.connect():
        sys.exit(1)
    
    try:
        if args.normal:
            feeder.feed_normal(count=args.count, interval=args.interval)
        elif args.extreme:
            feeder.feed_extreme(count=args.count, interval=args.interval)
        elif args.rapid:
            feeder.feed_rapid(count=args.count, interval=args.interval)
        elif args.boundary:
            feeder.feed_boundary(count=args.count, interval=args.interval)
        elif args.mixed:
            feeder.feed_mixed(duration=args.duration, interval=args.interval)
        else:
            # Run all tests by default
            print("=" * 60)
            print("COLOR SENSOR TEST DATA FEEDER")
            print("=" * 60)
            feeder.feed_normal(count=10, interval=1.0)
            feeder.feed_extreme(count=10, interval=0.5)
            feeder.feed_boundary(count=10, interval=0.3)
            feeder.feed_rapid(count=30, interval=0.1)
            feeder.feed_mixed(duration=10, interval=0.5)
            print("\n" + "=" * 60)
            print("All test data sent successfully!")
            print("=" * 60)
    except KeyboardInterrupt:
        print("\n\nStopping test data feeder...")
    finally:
        feeder.close()


if __name__ == "__main__":
    main()
