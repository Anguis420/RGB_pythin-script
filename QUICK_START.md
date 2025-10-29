# Quick Start Guide

Get up and running with the color sensor data logger in minutes!

## Installation

```bash
# Install required dependencies
pip install -r requirements.txt
```

## File Overview

| File | Purpose |
|------|---------|
| `serial_logger.py` | Main logger - logs serial data to CSV |
| `test_usb_serial.py` | **Sends test data to USB serial port** ⭐ |
| `test_color_sensor.py` | Generates test data without hardware |
| `feed_test_data.py` | Sends test data to serial port |
| `run_test.py` | Interactive menu for testing |
| `demo.py` | Interactive demo script |
| `test.bat` / `test.sh` | Quick test scripts |
| `TEST_GUIDE.md` | Comprehensive testing instructions |
| `README.md` | Full documentation |

## Quick Start Options

### Option 1: Generate Demo Data (No Hardware)

```bash
# Create demo CSV with sample color sensor data
python demo.py

# Or generate a test CSV file
python test_color_sensor.py --generate
```

### Option 1.5: Easy Test Menu (Recommended for New Users)

```bash
# Interactive menu-driven test
python run_test.py

# Or use batch/shell script
# Windows:
test.bat

# Linux/Mac:
bash test.sh
```

### Option 2: Test with Simulated Data

**Run test cases:**
```bash
# Run comprehensive tests
python test_color_sensor.py

# Run specific tests
python test_color_sensor.py --normal    # Normal data
python test_color_sensor.py --extreme   # Extreme values
python test_color_sensor.py --rapid     # Rapid updates
```

### Option 3: Use with Real Hardware

**Easy method with test runner:**
```bash
python run_test.py
# Follow the menu to select port and test type
```

**Manual method:**
1. **Find your serial port:**
   ```bash
   python serial_logger.py --list
   # or
   python test_usb_serial.py --list
   ```

2. **Start the logger in one terminal:**
   ```bash
   python serial_logger.py COM3
   ```

3. **Send test data in another terminal:**
   ```bash
   python test_usb_serial.py COM3
   ```

4. **Stop logging:** Press `Ctrl+C`

Data is saved in the `logs/` directory.

### Option 4: Full Integration Test (Virtual Serial Ports)

**Windows (using com0com):**
```bash
# Terminal 1 - Start logger
python serial_logger.py COM4

# Terminal 2 - Feed test data
python feed_test_data.py COM3
```

**Linux/Mac (using socat):**
```bash
# Create virtual ports
socat -d -d pty,raw,echo=0 pty,raw,echo=0

# Terminal 1 - Start logger
python serial_logger.py /dev/pts/2

# Terminal 2 - Feed test data
python feed_test_data.py /dev/pts/3
```

## Test Scenarios

### Scenario 1: Normal Color Sensor Data
```bash
python feed_test_data.py COM3 --normal --count 20
```
Sends 20 normal RGB readings with random values.

### Scenario 2: Extreme Values
```bash
python feed_test_data.py COM3 --extreme --count 15
```
Tests pure colors (black, white, red, green, blue, etc.)

### Scenario 3: Rapid Updates
```bash
python feed_test_data.py COM3 --rapid --count 50
```
High-frequency data (10 readings per second)

### Scenario 4: Boundary Testing
```bash
python feed_test_data.py COM3 --boundary --count 20
```
Tests min/max and edge values

### Scenario 5: Mixed Formats
```bash
python feed_test_data.py COM3 --mixed --duration 30
```
Tests multiple data formats (plain, CSV, JSON)

## Command Reference

### serial_logger.py
```bash
python serial_logger.py PORT [OPTIONS]

Options:
  PORT              Serial port (COM3, /dev/ttyUSB0, etc.)
  -b, --baud        Baud rate (default: 9600)
  -t, --timeout     Timeout in seconds (default: 1)
  -o, --output      Output directory (default: logs)
  --list            List available ports
```

### feed_test_data.py
```bash
python feed_test_data.py PORT [OPTIONS]

Options:
  PORT              Serial port
  -b, --baud        Baud rate (default: 9600)
  --normal          Feed normal data
  --extreme         Feed extreme values
  --rapid           Feed rapid updates
  --mixed           Feed mixed formats
  --boundary        Feed boundary test values
  --count           Number of readings (default: 20)
  --interval        Interval between readings (default: 1.0)
  --duration        Duration for continuous feeding (default: 30)
```

### test_usb_serial.py ⭐ (Recommended)
```bash
python test_usb_serial.py PORT [OPTIONS]

Options:
  PORT              Serial port (COM3, /dev/ttyUSB0, etc.)
  -b, --baud        Baud rate (default: 9600)
  --normal          Feed normal RGB data
  --extreme         Feed extreme RGB values
  --mixed           Feed mixed normal and extreme data
  --rapid           Use rapid interval (0.1 seconds)
  --count           Number of readings to send
  --duration        Duration in seconds (default: 30)
  --interval        Interval between readings
  --list            List available serial ports
```

### test_color_sensor.py
```bash
python test_color_sensor.py [OPTIONS]

Options:
  --generate        Generate test CSV file
  --normal          Run normal operation test
  --extreme         Run extreme values test
  --rapid           Run rapid updates test
```

## Example Workflows

### Workflow 1: Quick Test
```bash
# 1. Generate demo data
python demo.py

# 2. View results
# Check logs/demo_color_data_*.csv
```

### Workflow 2: Full Test Suite
```bash
# 1. Run all test cases
python test_color_sensor.py

# 2. Review test_results.csv
# Review logs/serial_data_*.csv
```

### Workflow 3: Integration Test
```bash
# 1. Setup virtual ports (see TEST_GUIDE.md)

# 2. Start logger
python serial_logger.py COM4 &

# 3. Feed test data
python feed_test_data.py COM3

# 4. Review CSV output
```

## Output Structure

```
your-project/
├── logs/                          # CSV output directory
│   ├── serial_data_20240115_103045.csv
│   ├── demo_color_data_20240115_103100.csv
│   └── test_color_data_20240115_103200.csv
├── test_results.csv               # Test summary
├── serial_logger.py               # Main logger
├── test_color_sensor.py           # Test generator
├── feed_test_data.py              # Data feeder
├── demo.py                        # Interactive demo
└── requirements.txt               # Dependencies
```

## CSV Format

```csv
Timestamp,Data
2024-01-15 10:30:45.123456,R:255 G:128 B:64 Lux:500.50
2024-01-15 10:30:46.234567,R:0 G:0 B:0 Lux:0.01
2024-01-15 10:30:47.345678,255,255,255,1000.00
```

## Troubleshooting

**Problem:** `ModuleNotFoundError: No module named 'serial'`
```bash
pip install pyserial
```

**Problem:** `Serial port not found`
```bash
# List available ports
python serial_logger.py --list
```

**Problem:** `Permission denied` (Linux/Mac)
```bash
sudo usermod -a -G dialout $USER
# Then logout and login again
```

## Next Steps

1. ✅ Run `python demo.py` to see sample data
2. ✅ Run `python test_color_sensor.py` to generate test cases
3. ✅ Read `TEST_GUIDE.md` for detailed testing
4. ✅ Read `README.md` for full documentation
5. ✅ Connect your hardware and start logging!

## Tips

- Use `--list` to find available serial ports
- Check CSV files in the `logs/` directory
- Use Ctrl+C to stop the logger safely
- Adjust `--interval` for different data rates
- Use `--count` to control test data volume
- Multiple formats are supported (plain, CSV, JSON)

## Support

For detailed testing instructions, see `TEST_GUIDE.md`
For full documentation, see `README.md`

Happy logging! 🎨
