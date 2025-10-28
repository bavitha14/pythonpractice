
# finding prime or not
def prime(a):
    if a < 2:
        return False
    for i in range(2, a):
        if a % i == 0:
            return False
    return True

n = int(input("Enter value "))

if prime(n):
    print(True)
else:
    print(False)




