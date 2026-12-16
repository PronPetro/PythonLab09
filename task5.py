fname = input("Enter file name: ")
file = open(fname)
lst = list()

for line in file:
    words = line.split()

    for word in words:
        if word not in lst:
            lst.append(word)

file.close()
lst.sort()

print(lst)