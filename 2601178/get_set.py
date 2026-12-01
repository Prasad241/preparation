# class Student:

#     def __init__(self):
#         self.__name="Prasad"

#     def get_name(self):
#         return self.__name

#     def set_name(self,name):
#         self.__name=name

# s1=Student()
# print("Old Name:",s1.get_name())
# s1.set_name("Rahul")
# print("New Name:",s1.get_name())





class Student:
    def __init__(self):
        self.__marks = 0

    def get_marks(self):

        return self.__marks

    def set_marks(self,marks):

        if marks < 0 or marks > 100:
            self.__marks=marks

        else:
            print("Invalid marks")

s1=Student()
s1.set_marks(85)
print(s1.get_marks())
s1.set_marks(55)
