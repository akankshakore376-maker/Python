# 1.1. Prime Number: Write a program to check whether a given number is prime or not.
n = 7
if n <= 1:
    print("Not Prime")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

#2.Largest of Three Numbers: Accept three numbers and find the largest without using max().
a = 10
b = 25
c = 15
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

#3.Palindrome Number: Check whether a given number is a palindrome without converting it into a string.
n = 121
temp = n
rev = 0
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#4.Armstrong Number: Check whether a given number is an Armstrong number.
n = 153
temp = n
total = 0
power = len(str(n))
while n > 0:
    digit = n % 10
    total = total + digit ** power
    n = n // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

#5.Fibonacci Series: Print the Fibonacci series up to N terms.
n = 7
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

#6.Find Second Largest: Find the second-largest element from a list without using sort().
a = [10, 45, 20, 89, 32]
largest = a[0]
for i in a:
    if i > largest:
        largest = i
print(largest)

#7. Find Second Largest: Find the second-largest element from a list without using sort().
a = [10, 45, 20, 89, 32]
largest = max(a)
a.remove(largest)
second_largest = max(a)
print("Second largest:", second_largest)

a = [10, 54, 20, 89, 32]
first = second = a[0]
for i in a:
    if i > first:
        second = first
        first = i
    elif i > second and i < first:
        second = i
print(second)

#8. Remove Duplicates: Remove duplicate elements from a list without using set().
a = [10, 20, 10, 30, 20, 40]
result = []
for i in a:
    if i not in result:
        result.append(i)
print(result)

#9. Separate Even and Odd: Create two separate lists containing even and odd numbers from the original list.
a = [10, 15, 20, 25, 30, 35, 40]
even = []
odd = []
for i in a:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:", even)
print("Odd numbers:", odd)

#10. Find Missing Number: Find the missing number from a list containing numbers from 1 to N.
a = [1, 2, 3, 5, 6]
n = 6
total = n * (n + 1) // 2
missing = total - sum(a)
print("Missing number:", missing)

#11. Find Largest and Smallest: Find the largest and smallest elements from a tuple without using max() and min().
a = (45, 12, 89, 23, 5, 67)
largest = a[0]
smallest = a[0]
for i in a:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i
print("Largest:", largest)
print("Smallest:", smallest)

#12. Count Element Occurrences: Count how many times a particular element appears in a tuple without using the count() method.
a = (10, 20, 10, 30, 10, 40)
search = 10
count = 0
for i in a:
    if i == search:
        count += 1
print(count)

#13. Find Common Elements: Find common elements between two lists using sets.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
set1 = set(list1)
set2 = set(list2)
common = set1 & set2
print(common)