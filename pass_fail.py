# 15. Write a Python script that reads a list of marks and prints “Pass” if all marks are above 40, otherwise “Fail”, using logical AND

def pass_fail_check(marks):
    result = True
    for i in marks:
        result = result and i>40
        if result:
            print("Pass")
        else:
            print("False")
marks = list(map(int,input().split()))
pass_fail_check(marks)