import threading
import time


def timer_1():
    for i in range(1, 5):
        print("Timer1:", i)
        time.sleep(1)


def timer_2():
    for i in range(10, 15):
        print("Timer2:", i)
        time.sleep(1)


thread1 = threading.Thread(target=timer_1)
thread2 = threading.Thread(target=timer_2)

thread1.start()
thread2.start()

thread1.join()
thread2.join()
