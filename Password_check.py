# 17. Write a Python program that asks for a password and grants access only if the password matches and the user has not exceeded 3 failed attempts (use while loop and logical operators).
password = "Password@99"
attempt = 0
max_attempt = 3

while attempt < max_attempt:
    pasw = input("Enter your Password: ")
    if password == pasw:
        print("Access Granted!")
        break
    else:
        attempt += 1
        print("Incorrect Password, Try Again")
if attempt == max_attempt:
    print("Access denied, No attempts left!!")
