import platform
import socket
import json
import psutil


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip


def get_system_info():

    ram = psutil.virtual_memory()

    disk = psutil.disk_usage("/")

    info = {
        "Operating System": platform.system() + " " + platform.release(),
        "Hostname": socket.gethostname(),
        "Processor": platform.processor(),
        "Architecture": platform.architecture()[0],
        "Python Version": platform.python_version(),

        "Physical CPU Cores": psutil.cpu_count(logical=False),
        "Logical CPU Cores": psutil.cpu_count(logical=True),

        "RAM (GB)": round(ram.total / (1024 ** 3), 2),

        "Disk Total (GB)": round(disk.total / (1024 ** 3), 2),
        "Disk Free (GB)": round(disk.free / (1024 ** 3), 2),

        "Local IP": get_local_ip()
    }

    return info


def save_to_json(info):
    with open("system_info.json", "w") as file:
        json.dump(info, file, indent=4)