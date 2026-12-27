try:
    # 1. Accept student name and marks
    name = input("Enter student name: ")
    marks = float(input("Enter marks (0-100): "))

    # 2. Raise ValueError if marks are out of range
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    print(f"Student: {name}, Marks: {marks}")

# 3. Handle the ValueError
except ValueError as e:
    print("Error:", e)

# 4. Always execute the finally block
finally:
    print("Program completed")
