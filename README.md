# System Information Tool

A simple Python tool that collects detailed system information and exports it to a JSON file.

## Features

- Display operating system information
- Show computer hostname
- Display processor information
- Show system architecture
- Display Python version
- Display physical and logical CPU cores
- Display total RAM
- Display total and free disk space
- Show local IP address
- Export system information to a JSON file

## Requirements

- Python 3.x
- psutil

## Installation

```bash
git clone https://github.com/devm-1111/system-information-tool.git
cd system-information-tool
pip install -r requirements.txt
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

Operating System  : Windows 11
Hostname          : DESKTOP-ABC123
Processor         : Intel(R) Core(TM) i5-12400F
Architecture      : 64bit
Python Version    : 3.13.5
Physical CPU Cores: 6
Logical CPU Cores : 12
RAM (GB)          : 31.91
Disk Total (GB)   : 931.51
Disk Free (GB)    : 520.44
Local IP          : 192.168.1.100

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
    "Physical CPU Cores": 6,
    "Logical CPU Cores": 12,
    "RAM (GB)": 31.91,
    "Disk Total (GB)": 931.51,
    "Disk Free (GB)": 520.44,
    "Local IP": "192.168.1.100"
}
```

## Technologies

- Python
- platform
- socket
- psutil
- JSON