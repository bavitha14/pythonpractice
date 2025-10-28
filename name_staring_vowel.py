def names_start_with_vowel(names):
    result = []
    for name in names:
        if name[0] in 'aeiou':  
            result.append(name)
    return result


names = []
for i in range(5):
    names.append(input("Name: ").strip())

vowel_names = names_start_with_vowel(names)
print("Names starting with vowel:", vowel_names)