def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    return


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

#Answer

def check_divisibility(num, divisor):
    """
    Checks if num is divisible by divisor.
    Both num and divisor must be numeric.
    Returns True if divisible, False otherwise.
    """

    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return False

    if divisor == 0:
        return False

    return num % divisor == 0


# Task 2 - Invoke the function

# Scenario 1
result1 = check_divisibility(10, 2)
print(result1)
#No reminder is True
# Scenario 2
result2 = check_divisibility(7, 3)
print(result2)
#Reminder is false