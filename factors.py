
def factors_of_numbers(n):
    print("factors are: ")
    for i in range(1,n+1):  #for loop to iterate in the range of numbers
        if(n%i == 0):       #checking if the number  divided with i gives  0
            print(i)

# main execution
num = int(input("Enter a number"))
factors_of_numbers(num)




