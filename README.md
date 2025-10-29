# USB Serial Data Logger

A Python script to log data from USB serial ports to CSV files with timestamps.

## Features

- Read data from any USB serial port
- Automatic timestamping of each data entry
- Saves data to CSV files
- Configurable baud rate and timeout
- Lists available serial ports
- Handles both text and binary data
- Graceful error handling

## Installation

1. Install Python 3.6 or higher
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

Or install directly:

```bash
pip install pyserial
```

## Usage

### Basic Usage

```bash
# Windows
python serial_logger.py COM3

# Linux/Mac
python serial_logger.py /dev/ttyUSB0
```

### Advanced Options

```bash
# Custom baud rate
python serial_logger.py COM3 -b 115200

# Custom output directory
python serial_logger.py COM3 -o my_data

# Set read timeout (in seconds)
python serial_logger.py COM3 -t 2

# List available serial ports
python serial_logger.py --list
```

### Command Line Arguments

- `port`: Serial port path (required, unless using --list)
- `-b, --baud`: Baud rate (default: 9600)
- `-t, --timeout`: Read timeout in seconds (default: 1)
- `-o, --output`: Output directory for CSV files (default: logs)
- `--list`: List available serial ports

## How It Works

1. Connects to the specified serial port
2. Creates a CSV file with timestamp in the filename
3. Reads data continuously from the serial port
4. Logs each line of data with a timestamp
5. Press Ctrl+C to stop logging and save the CSV file

## Output CSV Format

The CSV file has two columns:
- `Timestamp`: Date and time when data was received
- `Data`: The actual serial data

Example output:
```csv
Timestamp,Data
2024-01-15 10:30:45.123456,Hello World
2024-01-15 10:30:45.234567,Sensor reading: 25.5
2024-01-15 10:30:45.345678,Status: OK
```

## Troubleshooting

### "No module named 'serial'"
Install the required dependency:
```bash
pip install pyserial
```

### "Port not found"
List available ports:
```bash
python serial_logger.py --list
```

### "Permission denied" (Linux/Mac)
You may need to add your user to the dialout group:
```bash
sudo usermod -a -G dialout $USER
```
Then log out and log back in.

### Common Baud Rates
- 9600 (default)
- 19200
- 38400
- 57600
- 115200
- 230400
- 460800

## License

Free to use for any purpose.
