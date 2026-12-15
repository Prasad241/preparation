# class Student:
#     name="prasad"
#     roll_no=78

# def show():
#         # print(self.name)
#         # print(self.roll_no)
#     return s1.name
# s1=Student()

# print(show())












# class Students:
#     def display(self):
#         return "HElllo boi"

# s1=Students()
# print(s1.display())






# class Employee ():
    
#     def info(self):
#         self.name=input("Enter your name:")
#         self.age=int(input("Enter your age:"))
#         self.position=input("Enter your Position:")

#     def display(self):
#         try:
#             print(self.name)
#             print(self.age)
#             print(self.position)
#             if self.age<18 or self.age>50:
#                 raise ValueError("Must be Less than 50 and above 18")
#         except ValueError as e:
#             print("Age Error : ",e)

# e1=e2=Employee()
# e1.info()
# e1.display()
# e2.info()
# e2.display()



# 1
# try:
#     print("A")
#     x = 10 / 0
#     print("B")
# except ZeroDivisionError:
#     print("C")
# print("D")

# 2

# try:
#     x = int("50")
#     print(x)
# except ValueError:
#     print("Error")
# else:
#     print("Success")
# finally:
#     print("End")


# 3

# try:
#     x = int("abc")
#     print("A")
# except ValueError:
#     print("B")
# else:
#     print("C")
# finally:
#     print("D")

# 4
# try:
#     print(10 / 2)
# except ZeroDivisionError:
#     print("Error")
# finally:
#     print("Done")

# 5

# try:
#     x = 10
#     y = 0
#     print(x / y)
# except ValueError:
#     print("Value Error")
# except ZeroDivisionError:
#     print("Zero Division")
# else:
#     print("Success")
# finally:
#     print("Finished")


# 10
# try:
#     a = int("10")
#     b = int("hello")
#     c = 10 / 0
# except ZeroDivisionError:
#     print("Zero")
# except ValueError:
#     print("Value")
# else:
#     print("Else")
# finally:
#     print("Finally")
# print("End")



# ZeroDivisionError

# class User(Exception):

#     def accept(self):
#         try:

#             num=int(input("Enter Numbers:"))
            
#             if num<0:
#                 raise User("Invalid User")
#             x=100/num
#             print(x)    
#         except User as u:
#             print("Error",u)

#         except ZeroDivisionError:
#             print("Number 0 is not acceptable")

#         finally:
#             print("Calculation Completed")
# u1=User()
# u1.accept()





















# License Eligibility

# class License(Exception):

#     def info(self):
        
#         try:
#             age=int(input("Enter Your Age:"))
            
#             if age<18 :
#                 raise License("Not Eligible for Driving License")
#         except License as l:
#             print("ValueError:",l)
#         else:
#             print("Congrats You are Eligible")

# l1=License()
# l1.info()


# Accept Marks from user

# class Student():
#     def accept(self):
         
#         try:    
#             marks=int(input("Enter Your Marks:"))
#             if marks<0 or marks>100:
#                 raise ValueError("Invalid Marks!") 

#         except ValueError as v:
#             print("ValueError",v)

#         else:
#             print("you are pass")
# s1=Student()
# s1.accept()


# 6.Sequential execution
# import time

# def task1():
#     print("task 1 started")
#     time.sleep(2)
#     print("task one completed")

# def task2():
#     print("task 2 started")
#     time.sleep(2)
#     print("task 2 completed")

# task1()
# task2()

# 7.Creating a Thread:Thread() and target

# import threading

# def greet():
#     print("Hello from the thread")

# t1=threading.Thread(target=greet)


# 8.start()--- start a thread

# import threading

# def greet():
#     print("Hello from thread")
# t1=threading.Thread(target=greet)
# t1.start()
# print("Main program continues")

# 9.sleep() -- Pause Execution

# import time 

# print("start")
# time.sleep(1)
# print("After waiting")


# 10.Running two threads

# import threading
# import time

# def task1():
#     print("task 1 started")
#     time.sleep(2)
#     print("task 1 completed")

# def task2():
#     print("task 2 started")
#     time.sleep(2)
#     print("task 2 completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)
# t1.start()
# t2.start()

# 11.join() -- wait for a thread to finish

# import threading
# import time

# def task():
#     print("task started")
#     time.sleep(2)
#     print("task completed")

# t1=threading.Thread(target=task)
# t1.start()
# t1.join()
# print("Main program ended")

# using join() with two threads

# import threading
# import time

# def task1():
#     print("task 1 started")
#     time.sleep(2)
#     print("task 1 completed")

# def task2():
#     print("task 2 started")
#     time.sleep(2)
#     print("task 2 completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()
# print("Both task finished")


# 13.Synchronizing Threads

# import threading

# counter = 0

# def increase_counter():
#     global counter
#     for _ in range (100000):
#         counter+=1

# t1 = threading.Thread(target=increase_counter)
# t2 = threading.Thread(target=increase_counter)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("counter:",counter)


# Lock() -- Protect Shared Data

# import threading

# counter = 0
# lock = threading.Lock()

# def increase_counter():
#     global counter
#     for _ in range(100000):
#         with lock:
#             counter += 1

# t1 = threading.Thread(target=increase_counter)
# t2 = threading.Thread(target=increase_counter)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Counter:", counter)

# 14. acquire() and release() (manual Locking)

# practice 1

# import threading
# import time

# def task1():
#     print("task 1 started")
#     time.sleep(2)
#     print("task 2 completed")

# def task2():
#     print("task 2 started")
#     time.sleep(2)
#     print("task 2 completed")

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)
# t1.start()
# t2.start()
# t1.join()
# t1.join()

# 2

# import threading

# def display(name):
#     print(f"student name is {name}")
# t1=threading.Thread(target=display,args=("prasad",))
# t1.start()



# import threading 
# import time

# def download_file():
#     print("File Downloading...")
#     time.sleep(2)
#     print("File Downloaded Successfully")

# def send_email():
#     print("Sending Email...")
#     time.sleep(3)
#     print("Email sent Successfully") 

# def generate_report():
#     print("Generating Report...")
#     time.sleep(4) 
#     print("Report Generated Successfully")

# t1=threading.Thread(target=download_file)
# t2=threading.Thread(target=send_email)
# t3=threading.Thread(target=generate_report)

# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()


