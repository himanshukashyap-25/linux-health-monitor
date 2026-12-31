import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

RETENTION_DAYS = 7


def cleanup_reports():
    current_time = time.time()
    deleted = 0

    for file in REPORT_DIR.glob("health_report_*.txt"):
        age = current_time - file.stat().st_mtime

        if age > RETENTION_DAYS * 86400:
            file.unlink()
            deleted += 1

    print(f"Old reports deleted: {deleted}")


if __name__ == "__main__":
    cleanup_reports()
