#Task 1 – Print Formatting
print("Hello", "World", "Welcome", "Python", sep=" ")
print("Laptop", "Mouse", "Keyboard", sep=" | ")

#Task 2 – Variables
name = "Ram"
age = 22
city = "Chennai"

print(name, age, city, sep="-")
#Output
#Ram-22-Chennai

#Task 3 – Multiple Assignment
name, age, student = "Mani", 20, True

print(name, age, student)

#Task 4 – Indexing
word = "Python"

print("First letter:", word[0])
print("Third letter:", word[2])
print("Last letter:", word[-1])
#Output
#First letter: P
#Third letter: t
#Last letter: n

#Task 5 – Arithmetic Operators
print(25 + 10)
print(50 - 20)
print(8 * 5)
print(100 / 10)
print(10 % 3)
print(2 ** 4)
print(20 // 3)
#Output
#35
##30
#40
#10.0
#1
#16
#6

#Task 6 – BODMAS Expression
print(3 + 2 * 5 ** 2)
#Step:
5 ** 2 = 25
2 * 25 = 50
3 + 50 = 53
#Output
#53

#Task 7 – Assignment Operator
num = 50
num += 25
print(num)
#Output
#75
#Next:
num = 100
num /= 10
print(num)
#Output
#10.0

#Task 8 – Comparison Operators
print(10 > 5)
print(20 < 15)
print(5 == 5)
print(10 != 8)
print(7 >= 7)
print(6 <= 2)
#Output
#True
#False
#True
#True
#True
#False

#Task 9 – String Comparison
a = "apple"
b = "Apple"

print(a == b)
#Output
#False
#Reason:
#Python is case-sensitive, so "apple" and "Apple" are different.

#Task 10 – Logical Operators
print(10 > 5 and 5 == 5)
print(5 > 10 or 10 == 10)
print(not(5 > 2))
#Output
#True
#True
#False

#Task 11 – Membership Operator
numbers = [10,20,30,40,50]

print(20 in numbers)
print(60 in numbers)
print(30 not in numbers)
#Output
#True
#False
#False

#Task 12 – Swap Variables
a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)
#Output
#a = 20
#b = 10
#ask 13 – Bitwise XOR
a = 6
b = 3

print(a ^ b)
#Explanation:
#6  = 110
#3  = 011
#XOR= 101
#Output
#5

