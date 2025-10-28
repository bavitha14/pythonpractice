
#Using a for loop, generate a list of squares of only the odd numbers from 1 to 20.
def list_of_sqr_of_odd(start,end):
    square = []
    for i in range(start, end + 1):  #iterating in the range of two numbers
        if (i % 2 != 0):  
            square.append(i ** 2)    # adding the square of the number to the list
    return square

res = list_of_sqr_of_odd(1,20)
print(res)




        

