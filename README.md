# System Information Tool

A Python tool that collects detailed system information, exports it to a JSON file, and allows you to manage reports through an interactive menu.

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
- View the last saved report
- Delete the saved report
- Interactive menu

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
 System Information Tool v1.2
==============================

1. Generate system report
2. View last report
3. Delete report
4. Exit

Select an option:
```

## Output

The generated report is stored in `system_info.json`.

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