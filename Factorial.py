def factorial(x):
    """Factorial is where we multiply x by the number before and the number before it e.t.c"""
    if x == 0 or x == 1:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)
print("The factorial of 4 is", factorial(4))
print("The factorial of 9 is", factorial(9))
print("The factorial of 0 is", factorial(0))