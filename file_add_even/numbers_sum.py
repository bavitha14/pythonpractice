# 19. Write a script that opens a file named data.txt, reads its numbers, and prints the sum of only even numbers found in e file.

f = open(r"C:\pythonpractice\file_add_even\numbers.txt", "r")

even_sum = 0

for i in f:
    numbers = i.split()
    for num in numbers:
        n = int(num)  
        if n % 2 == 0:  
            even_sum += n

f.close()
print("Sum of even numbers:", even_sum)
