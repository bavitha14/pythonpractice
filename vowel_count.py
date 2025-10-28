def count_of_vowels(s):
    if len(s) == 0:
        return 0
    count = 0
    for char in s:
        if char in 'AEIOUaeiou':
            count += 1
    return count

txt = input("Enter a String: ")
print(count_of_vowels(txt))