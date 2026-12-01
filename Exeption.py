a = [10, 20, 30]
try:
    print(a[5])
except IndexError:
    print("Index not found")
finally:
    print("Finished")

#2.
a = "Hello"
b = 10
try:
    print(a + b)
except TypeError:
    print("Invalid data type")
finally:
    print("Finished")

#3.
a = 10
try:
    print(x)
except NameError:
    print("Variable not defined")
finally:
    print("found")

#4.
d = {"name": "Ram"}
try:
    print(d["age"])
except KeyError:
    print("Key not found")
finally:
    print("Finished")

#5.
a = 10
try:
    a.append(5)
except AttributeError:
    print("Attribute not found")
finally:
    print("Completed")

#6.
a = "Hello"
b = 10
try:
    print(a + b)
except TypeError:
    print("Invalid data type")
finally:
    print("stop")

#7.
a = "hello"
try:
    print(int(a))
except ValueError:
    print("Invalid value")
finally:
    print("Finished")

#8.
a = [10, 20, 30]
try:
    print(a[5])
except IndexError:
    print("Index not found")
finally:
    print("Finished")

#9.
filename = "abc.txt"
try:
    f = open(filename)
except FileNotFoundError:
    print("File not found")
finally:
    print("Founded")

#10.
name = "ABC"
try:
    import xyz
except ModuleNotFoundError:
    print("Module not found")
finally:
    print("completed")