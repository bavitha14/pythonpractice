# 18. Using nested if-else, write a program that classifies a triangle as equilateral, isosceles, or scalene based on user input sides.

s1 = float(input("Enter side a: "))
s2 = float(input("Enter side b: "))
s3=  float(input("Enter side c: "))

if (s1 + s2) > s3 and( s1 + s3) > s2 and (s2 + s3) > s1:
    # Nested if-else to classify
    if s1 == s2:
        if s2== s3:
            print(" Equilateral Triangle")
        else:
            print("Isosceles Triangle")
    else:
        if s2 == s3 or s1 == s3:
            print(" Isosceles Triangle")
        else:
            print("Scalene Triangle")
else:
    print("The sides do not form a triangle")
