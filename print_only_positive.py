def stop_when_negative():
    while True:  # while loop to check if the num is positive

        n = float(input("Enter numbers: "))
        if n<0:
            print("negative num")
            return n # by returning n the execution will stop when -ve num entered.
        else:
            print(n)


result = stop_when_negative()
print(result)