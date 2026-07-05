import platform
import socket
import json


def get_system_info():

    info = {
        "Operating System": platform.system() + " " + platform.release(),
        "Hostname": socket.gethostname(),
        "Processor": platform.processor(),
        "Architecture": platform.architecture()[0],
        "Python Version": platform.python_version(),
        "Local IP": socket.gethostbyname(socket.gethostname())
    }

    return info


def save_to_json(info):
    with open("system_info.json", "w") as file:
        json.dump(info, file, indent=4)