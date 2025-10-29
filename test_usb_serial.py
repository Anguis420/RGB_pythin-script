#!/usr/bin/env python3
"""
Direct USB Serial Data Feeder for Testing
Sends color sensor data directly to a USB serial port for testing the logger
"""

import serial
import time
import random
import sys
from datetime import datetime


def get_available_ports():
    """Get list of available serial ports"""
    try:
        import serial.tools.list_ports
        ports = serial.tools.list_ports.comports()
        return ports
    except:
        return []


def list_ports():
    """List all available serial ports"""
    ports = get_available_ports()
    print("\n" + "=" * 60)
    print("AVAILABLE SERIAL PORTS")
    print("=" * 60)
    
    if not ports:
        print("No serial ports found!")
        return
    
    for i, port in enumerate(ports, 1):
        print(f"\n{i}. {port.device}")
        print(f"   Description: {port.description}")
        if hasattr(port, 'manufacturer'):
            print(f"   Manufacturer: {port.manufacturer}")
        print(f"   Hardware ID: {port.hwid}")
    
    print("\n" + "=" * 60)


class USBColorSensorFeeder:
    """Feed color sensor data to USB serial port"""
    
    def __init__(self, port, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.serial_conn = None
    
    def connect(self):
        """Connect to USB serial port"""
        try:
            print(f"\nConnecting to {self.port} at {self.baudrate} baud...")
            self.serial_conn = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=1,
                parity=serial.PARITY_NONE,
                stopbits=serial.STOPBITS_ONE,
                bytesize=serial.EIGHTBITS
            )
            print("✓ Connected successfully!")
            print(f"  Port: {self.serial_conn.port}")
            print(f"  Baudrate: {self.serial_conn.baudrate}")
            print(f"  Timeout: {self.serial_conn.timeout}")
            return True
        except serial.SerialException as e:
            print(f"✗ Error: {e}")
            return False
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
            return False
    
    def send_line(self, data):
        """Send a line of data to serial port"""
        try:
            data_with_newline = data + '\n'
            self.serial_conn.write(data_with_newline.encode('utf-8'))
            return True
        except Exception as e:
            print(f"Error sending data: {e}")
            return False
    
    def generate_rgb_data(self, include_lux=True):
        """Generate realistic color sensor RGB data"""
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        
        if include_lux:
            lux = random.uniform(0.01, 1000)
            return f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
        else:
            return f"R:{r} G:{g} B:{b}"
    
    def generate_extreme_data(self):
        """Generate extreme RGB values"""
        extreme_colors = [
            (0, 0, 0),           # Black
            (255, 255, 255),     # White
            (255, 0, 0),         # Pure Red
            (0, 255, 0),         # Pure Green
            (0, 0, 255),         # Pure Blue
            (255, 255, 0),       # Yellow
            (255, 0, 255),       # Magenta
            (0, 255, 255),       # Cyan
            (128, 128, 128),     # Gray
            (1, 1, 1),           # Near black
            (254, 254, 254),     # Near white
        ]
        
        r, g, b = random.choice(extreme_colors)
        lux = random.uniform(0, 1000)
        return f"R:{r} G:{g} B:{b} Lux:{lux:.2f}"
    
    def feed_continuous_data(self, duration=30, interval=0.5, test_type='normal'):
        """Continuously feed data to serial port"""
        print(f"\n{'='*60}")
        print(f"FEEDING DATA TO USB SERIAL PORT")
        print(f"{'='*60}")
        print(f"Duration: {duration} seconds")
        print(f"Interval: {interval} seconds")
        print(f"Test Type: {test_type}")
        print(f"{'='*60}\n")
        
        start_time = time.time()
        count = 0
        
        try:
            while (time.time() - start_time) < duration:
                if test_type == 'normal':
                    data = self.generate_rgb_data()
                elif test_type == 'extreme':
                    data = self.generate_extreme_data()
                else:  # mixed
                    if random.random() < 0.7:
                        data = self.generate_rgb_data()
                    else:
                        data = self.generate_extreme_data()
                
                # Send data
                self.send_line(data)
                count += 1
                
                # Print status every 5 seconds
                elapsed = time.time() - start_time
                if count % 10 == 0 or count <= 5:
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    print(f"[{timestamp}] #{count} Sent: {data}")
                
                time.sleep(interval)
            
            print(f"\n✓ Completed! Sent {count} readings in {duration} seconds")
            
        except KeyboardInterrupt:
            print(f"\n\n⚠ Stopped by user after {count} readings")
    
    def feed_counted_data(self, count=20, interval=1.0, test_type='normal'):
        """Feed a specific count of data lines"""
        print(f"\n{'='*60}")
        print(f"FEEDING {count} DATA LINES TO USB SERIAL PORT")
        print(f"{'='*60}")
        print(f"Interval: {interval} seconds")
        print(f"Test Type: {test_type}")
        print(f"{'='*60}\n")
        
        for i in range(count):
            if test_type == 'normal':
                data = self.generate_rgb_data()
            elif test_type == 'extreme':
                data = self.generate_extreme_data()
            else:  # mixed
                if random.random() < 0.7:
                    data = self.generate_rgb_data()
                else:
                    data = self.generate_extreme_data()
            
            self.send_line(data)
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] [{i+1}/{count}] {data}")
            
            time.sleep(interval)
        
        print(f"\n✓ Completed! Sent {count} readings")
    
    def close(self):
        """Close serial connection"""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
            print("\n✓ Serial port closed")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Feed color sensor data to USB serial port for testing',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # List available ports
  python test_usb_serial.py --list
  
  # Feed normal data for 30 seconds
  python test_usb_serial.py COM3
  
  # Feed extreme values for 1 minute
  python test_usb_serial.py COM3 --extreme --duration 60
  
  # Feed 50 rapid readings
  python test_usb_serial.py COM3 --rapid --count 50
  
  # Feed mixed data for 2 minutes
  python test_usb_serial.py COM3 --mixed --duration 120
  
  # Test with different interval
  python test_usb_serial.py COM3 --interval 0.1 --duration 10
        """
    )
    
    parser.add_argument('port', nargs='?', help='Serial port (e.g., COM3, /dev/ttyUSB0)')
    parser.add_argument('-b', '--baud', type=int, default=9600,
                        help='Baud rate (default: 9600)')
    parser.add_argument('--normal', action='store_true',
                        help='Feed normal color sensor data (default)')
    parser.add_argument('--extreme', action='store_true',
                        help='Feed extreme RGB values')
    parser.add_argument('--mixed', action='store_true',
                        help='Feed mixed normal and extreme data')
    parser.add_argument('--rapid', action='store_true',
                        help='Use rapid interval (0.1 seconds)')
    parser.add_argument('--count', type=int,
                        help='Number of readings to send')
    parser.add_argument('--duration', type=int, default=30,
                        help='Duration in seconds for continuous feeding (default: 30)')
    parser.add_argument('--interval', type=float,
                        help='Interval between readings in seconds')
    parser.add_argument('--list', action='store_true',
                        help='List available serial ports')
    
    args = parser.parse_args()
    
    # List ports if requested
    if args.list:
        list_ports()
        return
    
    # Check if port is provided
    if not args.port:
        print("Error: Serial port is required!")
        print("\nUse --list to see available ports")
        parser.print_help()
        sys.exit(1)
    
    # Determine test type
    if args.extreme:
        test_type = 'extreme'
    elif args.mixed:
        test_type = 'mixed'
    else:
        test_type = 'normal'
    
    # Determine interval
    if args.interval:
        interval = args.interval
    elif args.rapid:
        interval = 0.1
    else:
        interval = 1.0
    
    # Create and run feeder
    feeder = USBColorSensorFeeder(port=args.port, baudrate=args.baud)
    
    if not feeder.connect():
        print("\nConnection failed. Use --list to find available ports.")
        sys.exit(1)
    
    try:
        if args.count:
            # Feed specific count
            feeder.feed_counted_data(
                count=args.count,
                interval=interval,
                test_type=test_type
            )
        else:
            # Feed for duration
            feeder.feed_continuous_data(
                duration=args.duration,
                interval=interval,
                test_type=test_type
            )
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    finally:
        feeder.close()


if __name__ == "__main__":
    main()
