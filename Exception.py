# try:
#     # 1. Accept student name and marks
#     name = input("Enter student name: ")
#     marks = float(input("Enter marks (0-100): "))

#     # 2. Raise ValueError if marks are out of range
#     if marks < 0 or marks > 100:
#         raise ValueError("Marks must be between 0 and 100.")

#     print(f"Student: {name}, Marks: {marks}")

# # 3. Handle the ValueError
# except ValueError as e:
#     print("Error:", e)

# # 4. Always execute the finally block
# finally:
#     print("Program completed")


class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""
    pass


def withdraw(accounts, user, amount):
    try:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        current_balance = accounts[user]

        if amount > current_balance:
            raise InsufficientFundsError("Insufficient funds.")

        accounts[user] -= amount
        return accounts[user]

    except KeyError:
        return "Account not found."
    except ValueError as e:
        return str(e)
    except InsufficientFundsError as e:
        return str(e)


# Example usage
balances = {"Alice": 500, "Bob": 120}

print(withdraw(balances, "Alice", 200))     # Output: 300
print(withdraw(balances, "Charlie", 50))    # Output: Account not found.
print(withdraw(balances, "Bob", 150))       # Output: Insufficient funds.
print(withdraw(balances, "Alice", -20))     # Output: Withdrawal amount must be positive.
