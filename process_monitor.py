import psutil

print("===== DEVOPS PROCESS MONITOR =====")

for process in psutil.process_iter(
    ['pid', 'name', 'memory_percent']
):
    try:
        info = process.info

        memory = info['memory_percent'] or 0

        print(
            "PID:", info['pid'],
            "| Name:", info['name'],
            "| Memory:", round(memory, 2), "%"
        )

        if memory > 10:
            print("WARNING: High memory usage!")

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

print("===== MONITORING COMPLETED =====")
