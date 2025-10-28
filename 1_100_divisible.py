# 16. Create a program that prints numbers between 1 and 100 that are divisible by either 3 or 5 but not both.
def divisible_either_3_5():
    n = 1
    while n <= 100:
        if (n % 3 == 0 or n % 5 == 0) and not (n % 3 == 0 and n % 5 == 0):
            print(n)
        n += 1

divisible_either_3_5()
