source = open(r"C:\pythonpractice\onefile_to_another\source.txt",'r')
destination = open(r"C:\pythonpractice\onefile_to_another\destination.txt",'w')

for i in source:
    if not i.lstrip().startswith("#"):
        destination.write(i)

source.close()
destination.close()