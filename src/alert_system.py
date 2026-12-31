import psutil
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config/settings.json"


def load_config():
    defaults = {
        "cpu_threshold": 80,
        "ram_threshold": 85,
        "disk_threshold": 90
    }

    try:
        with CONFIG_FILE.open("r") as file:
            config = json.load(file)

        for key in defaults:
            value = config[key]

            if type(value) not in (int, float):
                raise ValueError("Invalid threshold type")

            if not 0 <= value <= 100:
                raise ValueError("Invalid threshold range")

        return config

    except (OSError, ValueError, KeyError, TypeError):
        print("Invalid configuration. Using default thresholds.")
        return defaults


def check_alerts():
    config = load_config()

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    alerts = []

    if cpu >= config["cpu_threshold"]:
        alerts.append(f"WARNING: High CPU usage: {cpu}%")

    if ram >= config["ram_threshold"]:
        alerts.append(f"WARNING: High RAM usage: {ram}%")

    if disk >= config["disk_threshold"]:
        alerts.append(f"WARNING: High Disk usage: {disk}%")

    print("\n===== SYSTEM ALERTS =====")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("All system resources are within safe limits.")

    return alerts


if __name__ == "__main__":
    check_alerts()
