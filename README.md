# System Information Tool

A simple Python tool that collects basic system information and exports it to a JSON file.

## Features

- Display operating system information
- Show computer hostname
- Display processor information
- Show system architecture
- Display Python version
- Show local IP address
- Export system information to a JSON file
- No external dependencies required

## Requirements

- Python 3.x

## Installation

```bash
git clone https://github.com/devm-1111/system-information-tool.git
cd system-information-tool
```

## Usage

```bash
python main.py
```

Example:

```text
==============================
 System Information Tool
==============================

Operating System : Windows 11
Hostname         : DESKTOP-ABC123
Processor        : Intel(R) Core(TM) i5-12400F
Architecture     : 64bit
Python Version   : 3.13.5
Local IP         : 192.168.1.100

Information exported to system_info.json
```

## Output

The collected information is stored in `system_info.json`.

Example:

```json
{
    "Operating System": "Windows 11",
    "Hostname": "DESKTOP-ABC123",
    "Processor": "Intel(R) Core(TM) i5-12400F",
    "Architecture": "64bit",
    "Python Version": "3.13.5",
    "Local IP": "192.168.1.100"
}
```

## Technologies

- Python
- platform
- socket
- JSON