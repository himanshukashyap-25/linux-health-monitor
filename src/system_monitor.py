import psutil
import time
from datetime import datetime


def get_system_stats():
	print("\n============================SYSTEM HEALTH MONITOR=============")
	print("time:",datetime.now().strftime("%y-%m-%d %H:%M:%S"))


	cpu_usage=psutil.cpu_percent(interval=1)


	memory=psutil.virtual_memory()

	disk=psutil.disk_usage('/')

	print(f"\nCPU Usage: {cpu_usage}%")
	print(f"RAM Usage:{memory.percent}%")
	print(f"RAM Available:{memory.available/(1024**3):.2f}GB")
	print(f"Disk Usage:{disk.percent}%")
	print(f"Disk Free : { disk.free/(1024 ** 3):.2f} GB")

	print("===============================================")

if __name__=="__main__":
    get_system_stats()
