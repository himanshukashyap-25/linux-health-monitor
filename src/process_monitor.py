import psutil


def monitor_processes():
    processes = []

    for proc in psutil.process_iter(
        ['pid', 'name', 'memory_percent']
    ):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p['memory_percent'] or 0,
        reverse=True
    )

    print("\n===== TOP 5 MEMORY CONSUMING PROCESSES =====")

    for proc in processes[:5]:
        print(
            f"PID: {proc['pid']} | "
            f"Name: {proc['name']} | "
            f"RAM: {proc['memory_percent'] or 0:.2f}%"
        )


if __name__ == "__main__":
    monitor_processes()
