def palindrome(n):
    if n=='':
        return True
    res = 0
    org = n
    while n!= 0:
        rem = n%10
        res = res*10 + rem
        n = n//10
    if res == org:
        print("Number is palindrome")
    else:
        print("Not a palindrome")
num = int(input("enter a number"))
palindrome(num)