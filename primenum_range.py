# finding prime numbers between two
def range_of_prime(n, m):
    for i in range(n, m + 1): #iteration in the range of two numbers
        if i > 1:
            for j in range(2, i): #2nd iterator for the range of 2  and i
                if i % j == 0: #checking if the i % j is 0.
                    break
            else:
                print(i)
n = int(input("first num: "))
m = int(input("second num: "))
range_of_prime(n,m)