# 13. Write a Python program that checks if a number is divisible by both 3 and 5, but not by 7.
def check_number(n):
    if n % 3 ==0 and n % 5 ==0 and n % 7 != 0:
        return True
    else:
        False
num = int(input("Number: "))

if check_number(num):
    print("The  nummber is divisible by 3 and 5 but not 7")
else:
    print("It doesnot satisfy the condition")
    