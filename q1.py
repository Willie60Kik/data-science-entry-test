def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    return


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

#Answer

def swap(x, y):
    """
    Swap the value of x and y using only x and y as variables.
    Return -1 if x and y are not numeric.
    Print the swapped values if both x and y are numeric.
    """

    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap using only x and y
    x = x + y
    y = x - y
    x = x - y

    print("Swapped values:")
    print("x =", x)
    print("y =", y)


# Task 2 - Invoke the function

# Scenario 1
result = swap("Apple", 10)
print("Result:", result)
#"Apple" is a string, not a numeric value.
#The condition fails return -1.
# Scenario 2
swap(9, 17)
#Swapped values:
#x = 9
#y = 17
