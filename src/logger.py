import logging
import psutil
from pathlib import Path
from logging.handlers import RotatingFileHandler
from alert_system import check_alerts

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

handler = RotatingFileHandler(
    LOG_DIR / "system_health.log",
    maxBytes=1024 * 1024,
    backupCount=5
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[handler]
)


def log_system_health():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    logging.info(
        f"CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%"
    )

    alerts = check_alerts()

    for alert in alerts:
        logging.warning(alert)

    print("System health data saved successfully.")


if __name__ == "__main__":
    log_system_health()
