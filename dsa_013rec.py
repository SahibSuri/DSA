def factrec(n):
    if n<0:
        raise ValueError("factorial of any number less than zero can't be evaluated!!")
    
    if n == 0 or n == 1:
        return 1
    
    return n * factrec(n-1)

print(factrec(5))