n = int(input("How many characters to preview? "))
file = open("classnotes.txt", "r")
content = file.read(n)
print(content)
file.close()
file = open("classnotes.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
word = input("Which subject should be skipped? ")
file = open("classnotes.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
file = open("classnotes.txt", "r")
lines = file.readlines()
file.close()
newfile = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    newfile.write(lines[i])
newfile.close()
print("Odd lines saved to odd-lines.txt")