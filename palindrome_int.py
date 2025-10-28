def palindrome_integer(n):
    original = n
    reversed = 0
    # while loop to check if n>0 and reverse the integer
    while n>0:
        d = n%10
        reversed = reversed * 10 + d
        n= n//10
    return original == reversed
number = int(input("Enter Number: "))
print(palindrome_integer(number))