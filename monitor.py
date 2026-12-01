# Утилита для проверки состояния системы и сети
# Автор: Настя (ЕЭТК, 2 курс, ИСиП)

import os
import platform
import shutil
import socket
import datetime


def get_system_info():
    print("--- Система ---")
    print("Имя ПК:", socket.gethostname())
    print("ОС:", platform.system(), platform.release())
    print("Архитектура:", platform.machine())


def check_disk():
    print("\n--- Диск ---")
    disk_path = "C:\\" if platform.system() == "Windows" else "/"
    total, used, free = shutil.disk_usage(disk_path)

    gb = 1024 ** 3
    free_gb = round(free / gb, 1)
    total_gb = round(total / gb, 1)
    percent = round((used / total) * 100, 1)

    print(f"Свободно: {free_gb} ГБ из {total_gb} ГБ (занято {percent}%)")
    if percent > 85:
        print("Внимание: на диске заканчивается место!")


def check_internet():
    print("\n--- Сеть ---")
    try:
        socket.setdefaulttimeout(3)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(("8.8.8.8", 53))
        s.close()
        print("Интернет: есть подключение (DNS 8.8.8.8 доступен)")
    except Exception:
        print("Интернет: нет связи или сервер недоступен")


def save_log():
    now = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{now}] Проверка выполнена на {socket.gethostname()}\n")
    print("\nЗапись добавлена в log.txt")


if __name__ == "__main__":
    get_system_info()
    check_disk()
    check_internet()
    save_log()
