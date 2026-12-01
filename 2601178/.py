# import threading 
# import time

# def task1():
#     print("task1 started")
#     time.sleep(2)
#     print("task1 completed")

# def task2():
#     print("task2 started")
#     time.sleep(2)
#     print("task2 completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()


import threading
import time

def task1():
    print("task 1 started")
    time.sleep(2)
    print("task 1 completed")

def task2():
    print("task 2 started")
    time.sleep(2)
    print("task 2 completed")

t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t1.join()