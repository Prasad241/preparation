# try:
#     name=(input("Enter Your Name:"))
#     marks=float(input("Enter Your Marks"))


#     if marks < 0 or marks > 100:
#         raise ValueError("Enter Marks Between 0 to 100")

# except ValueError as e:
#     print("ValueError:",e)

# finally:
#     print("Program Completed!")




#Calculator with exception handling


# try:
#     a=int(input("Enter First Value:"))
#     b=int(input("Enter Second Value:"))
#     op=input("Choose OP:")

#     if op is "+":
#         c=a+b
#         print(c)

#     elif op is "-":
#         c=a-b
#         print(c)

        
#     elif op is "*":
#         c=a*b
#         print(c)
        
#     elif op is "/":
#         c=a/b
#         print(c)

#     else:
#         raise ValueError ("Invalid Operator:")


# except ZeroDivisionError:
#     print("Cannot Divide by Zero")

# except ValueError as e:
#     print(e)

# finally:
#     print("Program completed!")


try:
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        result = num1 + num2

    elif op == "-":
        result = num1 - num2

    elif op == "*":
        result = num1 * num2

    elif op == "/":
        result = num1 / num2

    else:
        raise ValueError("Invalid operator")

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError as e:
    print("Error:", e)

finally:
    print("Calculator program completed")




    