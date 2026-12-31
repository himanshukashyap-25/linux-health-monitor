from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "logs/system_health.log"
REPORT_DIR = BASE_DIR / "reports"


def generate_report():
    REPORT_DIR.mkdir(exist_ok=True)

    if not LOG_FILE.exists():
        print("No log data available.")
        return

    logs = LOG_FILE.read_text().splitlines()

    warnings = [
        line for line in logs
        if "| WARNING |" in line
    ]

    records = [
        line for line in logs
        if "| INFO |" in line
    ]

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    report_file = REPORT_DIR / f"health_report_{timestamp}.txt"

    with report_file.open("w") as file:
        file.write("===== SYSTEM HEALTH REPORT =====\n")
        file.write(f"Generated: {datetime.now()}\n")
        file.write(f"Total Records: {len(records)}\n")
        file.write(f"Total Warnings: {len(warnings)}\n")

        file.write("\n===== SYSTEM HISTORY =====\n")
        file.write("\n".join(logs))

    print(f"Report generated: {report_file}")


if __name__ == "__main__":
    generate_report()
