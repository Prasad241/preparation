# class Student:
#     name="prasad"
#     roll_no=78

# def show():
#         # print(self.name)
#         # print(self.roll_no)
#     return s1.name
# s1=Student()

# print(show())
# s2=Student()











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



#1
# try:
#     print("A")
#     x = 10 / 0
#     print("B")
# except ZeroDivisionError:
#     print("C")
# print("D")

#2

# try:
#     x = int("50")
#     print(x)
# except ValueError:
#     print("Error")
# else:
#     print("Success")
# finally:
#     print("End")


#3

# try:
#     x = int("abc")
#     print("A")
# except ValueError:
#     print("B")
# else:
#     print("C")
# finally:
#     print("D")

#4
# try:
#     print(10 / 2)
# except ZeroDivisionError:
#     print("Error")
# finally:
#     print("Done")

#5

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


#10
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



#ZeroDivisionError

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





















#License Eligibility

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


#Accept Marks from user

class Student():
    def accept(self):
         
        try:    
            marks=int(input("Enter Your Marks:"))
            if marks<0 or marks>100:
                raise ValueError("Invalid Marks!") 

        except ValueError as v:
            print("ValueError",v)

        else:
            print("you are pass")
s1=Student()
s1.accept()
    
