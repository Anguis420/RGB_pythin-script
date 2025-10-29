@echo off
REM Quick test script for Windows
echo ========================================
echo USB Serial Color Sensor Data Logger
echo Test Runner
echo ========================================
echo.

python test_usb_serial.py --list

echo.
echo ========================================
echo Enter the serial port name (e.g., COM3):
set /p PORT=
echo.

echo Choose test type:
echo 1. Normal data (30 seconds)
echo 2. Extreme values (30 seconds)
echo 3. Rapid updates (10 seconds)
echo 4. Mixed data (60 seconds)
set /p TEST_TYPE=

if "%TEST_TYPE%"=="1" python test_usb_serial.py %PORT% --normal --duration 30
if "%TEST_TYPE%"=="2" python test_usb_serial.py %PORT% --extreme --duration 30
if "%TEST_TYPE%"=="3" python test_usb_serial.py %PORT% --normal --duration 10 --interval 0.1
if "%TEST_TYPE%"=="4" python test_usb_serial.py %PORT% --mixed --duration 60

echo.
echo Test completed!
pause
