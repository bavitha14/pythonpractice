# 14. Using logical operators, write a program that accepts a user’s age and salary and determines if they are eligible for a loan (age ≥ 21 and salary ≥ ₹25,000).
age = int(input("Enter age: "))
salary = int(input("Enter salary: "))

if ((age >= 21) and (salary >= 25000)):
    print("Eligibile for loan")
else:
    print("Not eligigble")