
import datetime
import threading
import time

from grade import calculate_grade


# Q1. Create Student Class
class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = marks

        self.admission_date = datetime.date.today()

    # Q3. Getter
    def get_marks(self):
        return self.__marks

    # Q3. Setter
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks

    # Q4. Calculate Grade
    def get_grade(self):
        return calculate_grade(self.__marks)

    # Display Student Details
    def display(self):
        print("\n--- Student Details ---")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.__marks)
        print("Grade:", self.get_grade())
        print("Admission Date:", self.admission_date)


# Q8. Thread for Report Generation
def generate_report(student):
    print("\nGenerating Student Report...")
    time.sleep(2)
    print("Report Generated Successfully!")
    print("Student Name:", student.name)
    print("Grade:", student.get_grade())


# Q2. Create Object
# try:
s1 = Student(101, "Prasad", 85)

s1.display()

#     # Q3. Getter and Setter
#     print("\nOld Marks:", s1.get_marks())

#     s1.set_marks(90)

#     print("Updated Marks:", s1.get_marks())

#     # Q5. Exception Handling
#     try:
#         s1.set_marks(110)
#     except ValueError as e:
#         print("Invalid Marks:", e)

#     # Q6. Admission Date
#     print("Admission Date:", s1.admission_date)

#     # Q7. Imported Module
#     print("Grade:", calculate_grade(s1.get_marks()))

#     # Q8. Thread
#     t1 = threading.Thread(target=generate_report, args=(s1,))

#     t1.start()
#     t1.join()

#     print("Main Program Completed")

# except Exception as e:
#     print("Error:", e)
