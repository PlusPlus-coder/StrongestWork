import threading
import time


def counter():
    for i in range(1, 6):
        print("thread", i)
        time.sleep(1)


thread = threading.Thread(target=counter)

thread.start()

for i in range(1, 6):
    print("Main", i)
    time.sleep(1)
