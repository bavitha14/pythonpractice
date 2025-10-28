f = open(r"C:\pythonpractice\write_num_into_file\empty.txt", 'w')
even_count = 0
odd_count = 0

while True:
    n = input("Enter an integer (or type STOP to finish): ")
    if n.upper() == "STOP":
        break
    try:
        num = int(n)
        f.write(str(num) + "\n")
        f.flush()  
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    except ValueError:
        print("Invalid input!!")

f.close()

print("Total even numbers:", even_count)
print("Total odd numbers:", odd_count)
