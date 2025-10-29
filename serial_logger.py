#!/usr/bin/env python3
"""
USB Serial Data Logger to CSV
This script reads data from a USB serial port and logs it to CSV files.
"""

import serial
import csv
import time
import datetime
import argparse
import sys
import os
from pathlib import Path


class SerialLogger:
    def __init__(self, port, baudrate=9600, timeout=1, csv_dir='logs'):
        """
        Initialize the serial logger.
        
        Args:
            port: Serial port path (e.g., 'COM3' on Windows, '/dev/ttyUSB0' on Linux)
            baudrate: Serial baud rate (default: 9600)
            timeout: Read timeout in seconds
            csv_dir: Directory to save CSV files
        """
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self.csv_dir = Path(csv_dir)
        self.csv_dir.mkdir(exist_ok=True)
        
        # Generate timestamped CSV filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.csv_file = self.csv_dir / f"serial_data_{timestamp}.csv"
        
        self.serial_conn = None
        self.csv_writer = None
        self.csv_handle = None
        
    def connect(self):
        """Connect to the serial port."""
        try:
            print(f"Connecting to {self.port} at {self.baudrate} baud...")
            self.serial_conn = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout,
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
    
    def setup_csv(self):
        """Set up CSV file for writing."""
        try:
            self.csv_handle = open(self.csv_file, 'w', newline='', encoding='utf-8')
            self.csv_writer = csv.writer(self.csv_handle)
            
            # Write header
            self.csv_writer.writerow(['Timestamp', 'Data'])
            print(f"Logging to: {self.csv_file}")
            return True
        except Exception as e:
            print(f"Error setting up CSV file: {e}")
            return False
    
    def read_and_log(self):
        """Read data from serial port and write to CSV."""
        if not self.serial_conn or not self.serial_conn.is_open:
            print("Serial port is not open!")
            return False
        
        try:
            while True:
                if self.serial_conn.in_waiting > 0:
                    # Read data from serial port
                    data = self.serial_conn.readline()
                    
                    # Decode bytes to string
                    try:
                        decoded_data = data.decode('utf-8').strip()
                        if decoded_data:  # Only log non-empty data
                            # Get current timestamp
                            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
                            
                            # Write to CSV
                            self.csv_writer.writerow([timestamp, decoded_data])
                            self.csv_handle.flush()  # Ensure data is written immediately
                            
                            print(f"[{timestamp}] {decoded_data}")
                    except UnicodeDecodeError:
                        # If decoding fails, save as hex
                        hex_data = data.hex()
                        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
                        self.csv_writer.writerow([timestamp, f"HEX:{hex_data}"])
                        self.csv_handle.flush()
                        print(f"[{timestamp}] (Binary data) {hex_data}")
                
                # Small delay to avoid excessive CPU usage
                time.sleep(0.01)
                
        except KeyboardInterrupt:
            print("\nStopping logger...")
            return True
        except Exception as e:
            print(f"Error reading serial data: {e}")
            return False
    
    def close(self):
        """Close serial connection and CSV file."""
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
            print("Serial port closed.")
        
        if self.csv_handle:
            self.csv_handle.close()
            print(f"CSV file saved: {self.csv_file}")
    
    def run(self):
        """Run the logger."""
        if not self.connect():
            return False
        
        if not self.setup_csv():
            self.close()
            return False
        
        try:
            self.read_and_log()
        finally:
            self.close()
        
        return True


def list_serial_ports():
    """List available serial ports."""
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
            print(f"   Hardware ID: {port.hwid}")
            print()
    print("-" * 60)


def main():
    parser = argparse.ArgumentParser(
        description='Log USB serial data to CSV file',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python serial_logger.py COM3                           # Windows
  python serial_logger.py /dev/ttyUSB0                   # Linux
  python serial_logger.py COM3 -b 115200                # Custom baud rate
  python serial_logger.py COM3 -o my_logs               # Custom output directory
  python serial_logger.py --list                        # List available ports
        """
    )
    
    parser.add_argument('port', nargs='?', help='Serial port (e.g., COM3 or /dev/ttyUSB0)')
    parser.add_argument('-b', '--baud', type=int, default=9600, help='Baud rate (default: 9600)')
    parser.add_argument('-t', '--timeout', type=float, default=1, help='Read timeout in seconds (default: 1)')
    parser.add_argument('-o', '--output', default='logs', help='Output directory for CSV files (default: logs)')
    parser.add_argument('--list', action='store_true', help='List available serial ports')
    
    args = parser.parse_args()
    
    # List ports if requested
    if args.list:
        list_serial_ports()
        return
    
    # Check if port is provided
    if not args.port:
        print("Error: Serial port is required!")
        print("\nUse --list to see available ports")
        parser.print_help()
        sys.exit(1)
    
    # Create and run logger
    logger = SerialLogger(
        port=args.port,
        baudrate=args.baud,
        timeout=args.timeout,
        csv_dir=args.output
    )
    
    success = logger.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
