# import threading
# import time

# def task1():
#     print("task 1 started")
#     time.sleep(2)
#     print("task 1 completed")

# t=threading.Thread(target=task1)
# t.start()
# t.join()

# print("Main program continues")



# import threading
# import time

# def file():
#     print("file downloading")
#     time.sleep(2)
#     print("file downloaded successfully")

# def email():
#     print("Sending Email")
#     time.sleep(2)
#     print("Email sent Successfully")

# def report():
#     print("Generating Report")
#     time.sleep(2)
#     print("Report Generated Successfully")


# t1=threading.Thread(target=file)
# t2=threading.Thread(target=email)
# t3=threading.Thread(target=report)



# t1.start()
# t2.start()
# t3.start()

# t1.join()
# t2.join()
# t3.join()


# print("Everything looks clean")


# import threading
# import time
# class Bank(Exception):

    
#     def __init__(self):
        
       
#             self.pin=int(input("Enter 4 Digit Pin:"))
#             if self.pin != 2222:
#                 raise ValueError("Invalid Pin")
       

        
            
#             self.balance=int(input("Enter Balance:"))
#             self.deposit=int(input("Deposit:"))
#             self.withdraw=int(input("withdraw:"))
#             # self.deposit=int(input("Deposit:"))
   
#     def update(self):
#         self.balance=self.balance+self.deposit
        
#         try:

#             if self.withdraw > self.balance:
#                 raise Bank ("Insufficient Funds!")
#             self.balance=self.balance-self.withdraw

#         except Bank as v:
#             print(v)
    
    
    
    
#     def display(self):
#         print("Account Balance -->",self.balance)


#     def report(self):
#         print("Generating Account Balance")
#         time.sleep(2)
#         self.display()


# b1=Bank()
# b1.update()
# t1=threading.Thread(target=b1.report)
# t1.start()
# t1.join()


# Student Management System:

