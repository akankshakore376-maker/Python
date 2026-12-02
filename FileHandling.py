with open("marks.txt", "w") as f:
    f.write("Akanksha : 80\n")
    f.write("Riya :90\n")
    f.write("Raam : 75\n")
    f.write("Abhi : 85\n")
    f.write("Raj  : 95\n")

#2.
with open("marks.txt", "r") as f:
    data = f.read()
    print(data.upper())

#3.
with open("notes.txt", "a") as f:
    f.write("Python File Handling\n")

#4.
count = 0

with open("marks.txt", "r") as f:
    for line in f:
        if line.strip():
            count += 1
print("Total lines:", count)

#5.
with open("marks.txt", "r") as f:
    data = f.read()
count = data.lower().count("abhi")
print("Count:", count)

#6.
with open("marks.txt", "r") as f:
    lines = f.readlines()

with open("python_lines.txt", "w") as f:
    for line in lines:
        if "Python" in line:
            f.write(line)
#7.
with open("marks.txt", "r") as f:
    lines = f.readlines()
longest = max(lines, key=len)
print(longest)

#8.
with open("marks.txt", "r") as f:
    a = f.read()
with open("notes.txt", "r") as f:
    b = f.read()
with open("combined.txt", "w") as f:
    f.write(a + "\n" + b)

#9.
import os
if os.path.exists("input.txt"):
    with open("input.txt", "r") as f:
        print(f.read())
else:
    print("File does not exist")

#10.
while True:
    print("1. Add Record")
    print("2. Display Records")
    print("3. Search Name")
    print("4. Exit")

    ch = "2"

    if ch == "1":
        with open("marks.txt", "a") as f:
            f.write("Amit 80\n")
        print("Record Added")

    elif ch == "2":
        with open("marks.txt", "a+") as f:
            f.seek(0)
            print(f.read())

    elif ch == "3":
        with open("marks.txt", "r") as f:
            for line in f:
                if "Amit" in line:
                    print("Record Found:", line)

    elif ch == "4":
        break
    break