def factorial(n):
    if n<0:
        raise ValueError("Factorial of any number less than 0 can't be evaluated")
    
    result = 1
    for i in range(2 , n+1):
        result *= i
    return result

print(factorial(5))