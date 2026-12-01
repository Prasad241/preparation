# class Demo:
#     def greet(self):
#         return"Hello"

# c1=Demo()
# print(c1.greet())


# class Demo1:
#     name="prasad"
#     age=22

#     def display(self):

#         return d1.name,d1.age

# d1=Demo1()
# print(d1.display())



# class Employee:

#     def accept(self):
#         self.name=input("Enter Your Name:")
#         self.age=int(input("Enter Your Age:"))
#         self.state=input("Enter Your State:")

#     def display(self):

#         try:
#             print(self.name)
#             print(self.age)
#             print(self.state)

#             if self.age < 18 or self.age > 30:
#                 raise ValueError ("You are Not Eligible!")
#         except ValueError as e:
#             print("Age Invalid:",e)

        
# e1=Employee()
# e1.accept()
# e1.display()



import datetime

today=datetime.date.today()
print("Admission Date:",today)


import threading
import time

def report():
    print("Generating Report...")
    time.sleep(2)
    print("Report Generated")

t1=threading.Thread(target=report())
t1.start()
t1.join()