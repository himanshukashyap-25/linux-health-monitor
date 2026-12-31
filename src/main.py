from system_monitor import get_system_stats
from process_monitor import monitor_processes
from logger import log_system_health
from report_generator import generate_report
from cleanup import cleanup_reports


def main():
    print("\nSMART LINUX HEALTH MONITORING SYSTEM")

    get_system_stats()

    monitor_processes()

    log_system_health()

    cleanup_reports()

    generate_report()

    print("\nMonitoring completed successfully.")


if __name__ == "__main__":
    main()
