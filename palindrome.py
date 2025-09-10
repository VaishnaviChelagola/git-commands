def palindrome(n):
    if n=='':
        return True
    res = 0
    org = n
    while n!= 0:
        rem = n%10
        res = res*10 + rem
        n = n//10
    return res == org
num = int(input("enter a number"))
print(palindrome(num))