def is_armstrong(n: int) -> bool:
    if n<0:
        return False

    orignal = n
    k = len(str(n))
    total = 0

    while n>0:
        digit = n%10
        total += digit ** k
        n= n//10
    return total == orignal

print(is_armstrong(153))