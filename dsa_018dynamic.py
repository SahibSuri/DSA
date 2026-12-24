# dynamic programming method(top-down approach) memorization
def fib(n: int , memo: dict = {}) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n in memo:
        return memo[n]
    memo[n] = fib(n-1 , memo) + fib(n-2 , memo)
    return memo[n]

print(fib(50))
# better approach and also fast