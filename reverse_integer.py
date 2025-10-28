def reverse_number(n):
    reversed = 0
    while (n != 0):
        digit = n % 10      # To extract the last digit of the integer
        reversed = reversed * 10 + digit
        n = n // 10         # floor division 
    return reversed

num = int(input("Enter a number"))
print("Reversed :", reverse_number(num))
