# fibonacci series recursive approach
def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(50))
# poor performance for large numbers
# so better way is to use dynamic programming method(top-down approach) memorization