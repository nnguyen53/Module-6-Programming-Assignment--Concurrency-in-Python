import multiprocessing
import time
from datetime import datetime
from random import randint

def task(n):
    seconds = randint(0, 1)
    time.sleep(seconds)
    fmt = "%H:%M:%S"
    cTime = datetime.now().strftime(fmt)
    print(f"Task {n} complete at {cTime}.")

if __name__ == "__main__":
    # create processes
    p1 = multiprocessing.Process(target=task, args=(1,))
    p2 = multiprocessing.Process(target=task, args=(2,))
    p3 = multiprocessing.Process(target=task, args=(3,))

    # start them
    p1.start()
    p2.start()
    p3.start()

    # wait for them to finish
    p1.join()
    p2.join()
    p3.join()
