def is_palindrome(n:int) -> bool:
    if n<0:
        return False

    orignal = n
    reversed_num = 0
    while n>0:
        last_dig = n%10
        reversed_num = (reversed_num*10) + last_dig
        n = n//10
    
    return orignal == reversed_num

print(is_palindrome(121))