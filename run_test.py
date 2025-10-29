#!/usr/bin/env python3
"""
Easy test runner for USB serial color sensor data logging
Provides a simple menu-driven interface for testing
"""

import sys
import os
import subprocess


def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print header"""
    print("=" * 70)
    print("  COLOR SENSOR DATA LOGGER - TEST RUNNER")
    print("=" * 70)
    print()


def list_ports():
    """List available serial ports"""
    print("\n📋 Listing available ports...")
    subprocess.run([sys.executable, 'test_usb_serial.py', '--list'])


def show_menu():
    """Show main menu"""
    print_header()
    print("Select a test option:\n")
    print("1. List available serial ports")
    print("2. Feed normal color sensor data (30 seconds)")
    print("3. Feed extreme RGB values (30 seconds)")
    print("4. Feed rapid data updates (10 seconds)")
    print("5. Feed mixed data (normal + extreme, 60 seconds)")
    print("6. Feed boundary test values (20 readings)")
    print("7. Custom test (you specify parameters)")
    print("8. Generate demo CSV data (no hardware)")
    print("9. Exit")
    print()


def get_port_input():
    """Get serial port from user"""
    print("\nEnter serial port:")
    print("  Windows: COM3, COM4, etc.")
    print("  Linux/Mac: /dev/ttyUSB0, /dev/ttyACM0, etc.")
    print()
    port = input("Serial port: ").strip()
    return port if port else None


def run_test(option):
    """Run selected test"""
    port = get_port_input()
    if not port:
        print("❌ No port specified")
        return
    
    print(f"\n🚀 Starting test on {port}...\n")
    
    if option == 1:
        list_ports()
    
    elif option == 2:
        # Normal data
        subprocess.run([
            sys.executable, 'test_usb_serial.py', port,
            '--normal', '--duration', '30', '--interval', '1.0'
        ])
    
    elif option == 3:
        # Extreme values
        subprocess.run([
            sys.executable, 'test_usb_serial.py', port,
            '--extreme', '--duration', '30', '--interval', '0.5'
        ])
    
    elif option == 4:
        # Rapid updates
        subprocess.run([
            sys.executable, 'test_usb_serial.py', port,
            '--normal', '--duration', '10', '--interval', '0.1'
        ])
    
    elif option == 5:
        # Mixed data
        subprocess.run([
            sys.executable, 'test_usb_serial.py', port,
            '--mixed', '--duration', '60', '--interval', '0.5'
        ])
    
    elif option == 6:
        # Boundary values
        subprocess.run([
            sys.executable, 'feed_test_data.py', port,
            '--boundary', '--count', '20'
        ])
    
    elif option == 7:
        # Custom test
        print("\nCustom Test Options:")
        print("1. Duration-based test")
        print("2. Count-based test")
        choice = input("\nChoose (1 or 2): ").strip()
        
        if choice == '1':
            duration = input("Duration in seconds: ").strip()
            test_type = input("Type (normal/extreme/mixed): ").strip() or 'normal'
            interval = input("Interval in seconds (default 1.0): ").strip() or '1.0'
            
            test_type_arg = f'--{test_type}'
            subprocess.run([
                sys.executable, 'test_usb_serial.py', port,
                test_type_arg, '--duration', duration, '--interval', interval
            ])
        
        elif choice == '2':
            count = input("Number of readings: ").strip()
            test_type = input("Type (normal/extreme/mixed): ").strip() or 'normal'
            interval = input("Interval in seconds (default 1.0): ").strip() or '1.0'
            
            test_type_arg = f'--{test_type}'
            subprocess.run([
                sys.executable, 'test_usb_serial.py', port,
                test_type_arg, '--count', count, '--interval', interval
            ])
    
    elif option == 8:
        # Generate demo data
        print("\n📊 Generating demo data...")
        subprocess.run([sys.executable, 'demo.py'])
    
    print("\n✅ Test completed!")
    input("\nPress Enter to continue...")


def main():
    """Main menu loop"""
    while True:
        clear_screen()
        print_header()
        show_menu()
        
        try:
            choice = input("Enter choice (1-9): ").strip()
            
            if choice == '9':
                print("\n👋 Goodbye!")
                break
            
            choice = int(choice)
            
            if choice in [1]:
                list_ports()
                input("\nPress Enter to continue...")
            
            elif choice in [2, 3, 4, 5, 6, 7, 8]:
                run_test(choice)
            
            else:
                print("❌ Invalid choice. Please try again.")
                input("\nPress Enter to continue...")
        
        except ValueError:
            print("❌ Please enter a valid number")
            input("\nPress Enter to continue...")
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break


if __name__ == "__main__":
    main()
