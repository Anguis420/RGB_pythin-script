# Color Sensor Data Logger - Test Guide

This guide explains how to test the serial logger with simulated color sensor data.

## Overview

Three main test components:
1. **serial_logger.py** - Logs serial data to CSV
2. **test_color_sensor.py** - Generates test data and creates test cases
3. **feed_test_data.py** - Feeds test data to a serial port

## Test Scenarios

### Scenario 1: Generate Test Data (No Real Hardware Needed)

Generate a CSV file with test color sensor data:

```bash
python test_color_sensor.py --generate
```

This creates a `test_color_data_YYYYMMDD_HHMMSS.csv` file with sample data including:
- Normal RGB values (0-255)
- Extreme values (pure colors, black, white)
- Boundary test values
- Various data formats

### Scenario 2: Run Test Suite

Run comprehensive test cases:

```bash
# Run all tests
python test_color_sensor.py

# Run only specific tests
python test_color_sensor.py --normal      # Normal operation
python test_color_sensor.py --extreme     # Extreme values
python test_color_sensor.py --rapid       # Rapid updates
```

### Scenario 3: Testing with Virtual Serial Ports

#### Option A: Using com0com (Windows)

1. **Install com0com** (Virtual Serial Port Driver for Windows):
   - Download from: https://sourceforge.net/projects/com0com/
   - Install it
   - Create a virtual port pair (e.g., COM3 <-> COM4)

2. **Open two terminals:**

   **Terminal 1 - Logger:**
   ```bash
   python serial_logger.py COM4 -b 9600
   ```

   **Terminal 2 - Test Data Feeder:**
   ```bash
   python feed_test_data.py COM3 -b 9600
   ```

#### Option B: Using socat (Linux/Mac)

1. **Install socat:**
   ```bash
   # Linux
   sudo apt-get install socat
   
   # Mac
   brew install socat
   ```

2. **Create virtual serial port pair:**
   ```bash
   socat -d -d pty,raw,echo=0 pty,raw,echo=0
   ```
   This will output something like:
   ```
   2024/01/01 12:00:00 socat[1234] N PTY is /dev/pts/2
   2024/01/01 12:00:01 socat[1234] N PTY is /dev/pts/3
   ```

3. **Open two terminals:**

   **Terminal 1 - Logger:**
   ```bash
   python serial_logger.py /dev/pts/2 -b 9600
   ```

   **Terminal 2 - Test Data Feeder:**
   ```bash
   python feed_test_data.py /dev/pts/3 -b 9600
   ```

### Scenario 4: Testing with Real Hardware

If you have a real color sensor connected to USB:

1. **Find your serial port:**
   ```bash
   python serial_logger.py --list
   ```

2. **Start the logger:**
   ```bash
   python serial_logger.py COM3 -b 9600
   ```

3. **(Optional) Use the feeder to send test data if your hardware supports it**

## Test Cases

### Test 1: Normal Operation
- Generates normal RGB values (0-255)
- Sends data every 1 second for 10 seconds
- Expected result: Clean CSV log with timestamps

**Run:**
```bash
python test_color_sensor.py --normal
```

### Test 2: Extreme Values
- Generates extreme RGB values:
  - Pure black (0, 0, 0)
  - Pure white (255, 255, 255)
  - Pure colors (red, green, blue, yellow, magenta, cyan)
- Tests boundary conditions
- Expected result: Proper logging of extreme values

**Run:**
```bash
python test_color_sensor.py --extreme
```

### Test 3: Rapid Updates
- Sends data every 0.1 seconds
- Tests high-frequency data handling
- Expected result: All data captured without loss

**Run:**
```bash
python test_color_sensor.py --rapid
```

### Test 4: Mixed Formats
- Tests different data formats:
  - Plain text: `R:255 G:128 B:64 Lux:123.45`
  - CSV: `255,128,64,123.45`
  - JSON: `{"r":255,"g":128,"b":64,"lux":123.45}`
- Expected result: All formats logged correctly

**Run:**
```bash
# Full test
python test_color_sensor.py

# Just mixed format
python feed_test_data.py COM3 --mixed --duration 30
```

### Test 5: Boundary Values
- Tests min/max and edge values:
  - (0, 0, 0) - Minimum
  - (255, 255, 255) - Maximum
  - (1, 1, 1) - Near minimum
  - (254, 254, 254) - Near maximum
- Expected result: Proper handling of boundary conditions

**Run:**
```bash
python feed_test_data.py COM3 --boundary --count 20
```

## Comprehensive Test Flow

### Complete Integration Test

1. **Start Logger:**
   ```bash
   python serial_logger.py COM4 -b 9600
   ```

2. **Feed All Test Data:**
   ```bash
   python feed_test_data.py COM3 -b 9600
   ```

3. **Verify Output:**
   - Check `logs/` directory for CSV file
   - Open CSV and verify:
     - All data is present
     - Timestamps are correct
     - No data corruption
     - Proper formatting

## Test Data Formats

### Plain Format
```
R:255 G:128 B:64 Lux:123.45
```

### CSV Format
```
255,128,64,123.45
```

### JSON Format
```
{"r":255,"g":128,"b":64,"lux":123.45}
```

## Expected Results

After running tests, you should have:

1. **CSV files in `logs/` directory:**
   - Format: `serial_data_YYYYMMDD_HHMMSS.csv`
   - Columns: `Timestamp, Data`

2. **Test results CSV:**
   - `test_results.csv` - Summary of all test cases

3. **Log file with color sensor data:**
   - Contains RGB values
   - Contains timestamps
   - Shows various test scenarios

## Troubleshooting

### "Serial port not found"
- Check available ports: `python serial_logger.py --list`
- Ensure virtual port pair is created correctly
- Check permissions (Linux/Mac)

### "No data being logged"
- Verify serial port settings match (baud rate, etc.)
- Check connection between ports
- Test with simpler data first

### "Data corruption"
- Check if baud rate is correct
- Verify cable/connection quality (if using real hardware)
- Try different timeout values

### "Import errors"
```bash
pip install pyserial
```

## Test Summary

| Test Case | Data Type | Frequency | Duration | Purpose |
|-----------|-----------|-----------|----------|---------|
| Normal | Random RGB | 1 Hz | 10s | Basic functionality |
| Extreme | Boundary RGB | 2 Hz | 5s | Edge cases |
| Rapid | Random RGB | 10 Hz | 3s | High-frequency handling |
| Boundary | Min/Max RGB | 3 Hz | 5s | Value limits |
| Mixed | Various formats | 2 Hz | 10s | Format compatibility |
| JSON | JSON format | 1.25 Hz | 5s | Structured data |

## Automation

### Batch Test Script (Windows)
```batch
@echo off
echo Starting comprehensive tests...
python test_color_sensor.py
pause
```

### Shell Script (Linux/Mac)
```bash
#!/bin/bash
echo "Starting comprehensive tests..."
python3 test_color_sensor.py
echo "Tests complete!"
```

## Next Steps

1. Run all test cases
2. Review generated CSV files
3. Verify data integrity
4. Test with real hardware
5. Customize test parameters as needed
