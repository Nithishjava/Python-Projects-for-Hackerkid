# user defined module - alarmclock
import time
import winsound
import datetime

alarm_time = input("Enter the time to set alarm in (HH:MM:SS) format: ")

print(alarm_time)
while True:
    ct = datetime.datetime.now()
    current_time = ct.strftime("%H:%M:%S")
    print(current_time)
    if current_time==alarm_time:
        print("Wake up!")
        winsound.Beep(1000, 10000)#frequency, duration in ms
        break
    time.sleep(1)#check every second

