fname = input("Enter file name: ")

if len(fname) < 1:
    fname = "mbox-short.txt"

file = open(fname)

count = 0
for line in file:
    if line.startswith("From "):
        words = line.split()
        print(words[1])
        count += 1

file.close()

print("There were", count, "lines in the file with From as the first word")