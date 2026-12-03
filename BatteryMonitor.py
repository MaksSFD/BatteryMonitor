import datetime
import time

import psutil

print("=" * 40)
print("Программа запущена")
print("-" * 40)

while True:
    battery = psutil.sensors_battery()
    now = datetime.datetime.now()

    print(now.strftime("%d.%m.%Y %H:%M:%S"))
    print(f"Заряд батареи: {battery.percent} %")

    if battery.power_plugged:
        print("Питание от сети")
    else:
        print("Питание отключено")
        if battery.secsleft >= 0:
            hours = battery.secsleft // 3600
            minutes = battery.secsleft % 3600 // 60
            seconds = battery.secsleft % 60
            print(f"Оставшееся время работы: {hours:02d}:{minutes:02d}:{seconds:02d}")
        else:
            print("Время неизвестно")

    print("-" * 40)
    time.sleep(5)
