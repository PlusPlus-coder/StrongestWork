import threading
import time


def timer(name):
    for i in range(1, 4):
        print(name, i)
        time.sleep(1)


thread1 = threading.Thread(target=timer, args=("Runner 1",))
thread2 = threading.Thread(target=timer, args=("Runner 2",))
thread3 = threading.Thread(target=timer, args=("Runner 3",))

thread1.start()
thread1.join()
thread2.start()
thread2.join()
thread3.start()
thread3.join()
