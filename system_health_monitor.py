import os
import shutil
import platform
import time

REFRESH_TIME = 5  # seconds


def clear_screen():
    os.system("cls")


def get_cpu_usage():
    output = os.popen("wmic cpu get loadpercentage").read()
    lines = output.strip().split("\n")
    return lines[-1].strip()


def get_memory_usage():
    output = os.popen("wmic OS get FreePhysicalMemory,TotalVisibleMemorySize /Value").read()

    lines = output.split("\n")
    data = {}

    for line in lines:
        if "=" in line:
            key, value = line.split("=")
            data[key.strip()] = value.strip()

    total = int(data["TotalVisibleMemorySize"]) / 1024
    free = int(data["FreePhysicalMemory"]) / 1024
    used = total - free

    return round(used / 1024, 2), round(total / 1024, 2)


def get_disk_usage():
    total, used, free = shutil.disk_usage("C:/")
    total_gb = round(total / (1024 ** 3), 2)
    used_gb = round(used / (1024 ** 3), 2)
    return used_gb, total_gb


def display_system_info():
    while True:
        clear_screen()

        print("------ WINDOWS SYSTEM HEALTH MONITOR ------\n")

        print("System Name:", platform.node())
        print("OS:", platform.system(), platform.release())

        cpu = get_cpu_usage()
        print("\nCPU Usage:", cpu, "%")

        used_ram, total_ram = get_memory_usage()
        print("Memory Usage:", used_ram, "GB /", total_ram, "GB")

        used_disk, total_disk = get_disk_usage()
        print("Disk Usage (C Drive):", used_disk, "GB /", total_disk, "GB")

        print("\nRefreshing every", REFRESH_TIME, "seconds...")
        print("Press CTRL + C to exit")

        time.sleep(REFRESH_TIME)


if __name__ == "__main__":
    display_system_info()
