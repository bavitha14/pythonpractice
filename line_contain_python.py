f = open("pythontext.txt", 'r')
for line in f:
    # checking if the line contains the word "python".
    if "python" in line:  
        print(line)
