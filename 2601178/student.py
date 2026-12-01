# # ================================
# #      STUDENT MANAGEMENT SYSTEM
# # ================================

# # 1. Add Student
# # 2. Display All Students
# # 3. Search Student
# # 4. Update Student Marks
# # 5. Calculate Grade
# # 6. Display Scholarship Details
# # 7. Generate Student Report
# # 8. Compare Student Marks
# # 9. Exit

# # Enter your choice:
# import threading
# import time


# class Student():
#     def __init__(self,name,age,roll_no):
#         self.name=name
#         self.age=age
#         self.roll_no=roll_no
#         self.__marks=123
        

#     def __add__(self,other):
#         return self.name+other.name

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self,marks):
#         if marks > 0 or marks < 100:
#             self.__marks=marks
#             print(self.__marks)
#         else:
#             print("Invalid marks")

#     def display(self):
#         print(self.name)

    

#     def task(self):
#         print("Generating report:")
#         time.sleep(2)
        
#         print("GEnerated Successfully:")
#         self.display()

# # t1=Teacher("Prasad",22,178)
# # t1.display()
# s1=Student("Prasad",22,68)
# s2=Student("sujal",21,55)
# print(s1+s2)

# t1=threading.Thread(target=s1.task)
# t1.start()



















# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

# Child class inheriting from Animal
class Dog(Animal):
    def bark(self):
        return f"{self.name} barks!"

dog = Dog("Buddy")
print(dog.speak())  # Inherited method: Buddy makes a sound.
print(dog.bark())   # Child method: Buddy barks!
