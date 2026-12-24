# palidrome check using recursion
def palindrome(s: str) -> bool:
    def helper(left: int , right: int) -> bool:
        if left>=right:
            return True
        
        if s[left] != s[right]:
            return False
        
        return helper(left+1 , right-1)
    return helper(0 , len(s)-1)

print(palindrome("Sahibs"))
print(palindrome("racecar"))