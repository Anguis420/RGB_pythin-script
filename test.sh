#!/bin/bash
# Quick test script for Linux/Mac

echo "========================================"
echo "USB Serial Color Sensor Data Logger"
echo "Test Runner"
echo "========================================"
echo

python3 test_usb_serial.py --list

echo
echo "========================================"
echo "Enter the serial port name (e.g., /dev/ttyUSB0):"
read PORT
echo

echo "Choose test type:"
echo "1. Normal data (30 seconds)"
echo "2. Extreme values (30 seconds)"
echo "3. Rapid updates (10 seconds)"
echo "4. Mixed data (60 seconds)"
read TEST_TYPE

case $TEST_TYPE in
    1)
        python3 test_usb_serial.py $PORT --normal --duration 30
        ;;
    2)
        python3 test_usb_serial.py $PORT --extreme --duration 30
        ;;
    3)
        python3 test_usb_serial.py $PORT --normal --duration 10 --interval 0.1
        ;;
    4)
        python3 test_usb_serial.py $PORT --mixed --duration 60
        ;;
    *)
        echo "Invalid choice"
        ;;
esac

echo
echo "Test completed!"
