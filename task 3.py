#1. Print numbers from 1 to 50
from re import Pattern


for i in range(1, 51):
    print(i)
#2. Even numbers (1–100)
for i in range(1, 101):
    if i % 2 == 0:
        print(i)
#3. Odd numbers (1–100)
for i in range(1, 101):
    if i % 2 != 0:
        print(i)
#4. Multiplication table of 7
for i in range(1, 11):
    print("7 x", i, "=", 7 * i)
#5. Sum of 1 to 100
total = 0
for i in range(1, 101):
    total += i
print(total)
#6. Reverse 50 to 1
for i in range(50, 0, -1):
    print(i)
#7. Count numbers divisible by 3
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print(count)
#8. Squares (1–10)
for i in range(1, 11):
    print(i * i)
#9. Cubes (1–10)
for i in range(1, 11):
    print(i ** 3)
#10. Input n
n = int(input("Enter number: "))
for i in range(1, n + 1):
    print(i)
#Section 2: While Loop (11–15)
#11. Print 1 to 20
i = 1
while i <= 20:
    print(i)
    i += 1
#12. Factorial
n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(fact)
#13. Reverse a number
num = int(input("Enter number: "))
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print(rev)
#14. Count digits
num = int(input("Enter number: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print(count)
#15. Stop input
while True:
    text = input("Enter (type stop to exit): ")
    if text == "stop":
        break
# Section 3: Nested Loop (16–20)
#16. Pattern *
for i in range(1, 5):
    print("*" * i)
#17. Pattern numbers
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()
#18. Tables 1–5
for i in range(1, 6):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()
#19. A B C pattern
for i in range(3):
    print("A B C")
#20. Matrix 1–9
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()
# Section 4: String Basics (21–25)
text = input("Enter string: ")
#21. Count characters
print(len(text))
#22. Count vowels
count = 0
for ch in text:
    if ch.lower() in "aeiou":
        count += 1
print(count)
#23. Count consonants
count = 0
for ch in text:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count += 1
print(count)
#24. Reverse string
rev = ""
for ch in text:
    rev = ch + rev
print(rev)
#25. Palindrome
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
# Section 5: String Slicing (26–30)
text = input("Enter string: ")
#26. First 5 characters
print(text[:5])
#27. Last 3 characters
print(text[-3:])
#28. Reverse string
print(text[::-1])
#29. Every 2nd character
print(text[::2])
#30. Remove first & last
print(text[1:-1])
# Section 6: List Basics (31–35)
lst = [10, 20, 30, 40, 50]
#31. Sum
print(sum(lst))
#32. Max
print(max(lst))
#33. Min
print(min(lst))
#34. Count elements
print(len(lst))
#35. Check element
if 20 in lst:
    print("Exists")
# Section 7: List Operations (36–40)
lst = []
#36. Append
lst.append(10)
lst.append(20)
lst.append(30)
print(lst)
#37. Insert
lst.insert(1, 15)
print(lst)
#38. Remove
lst.remove(20)
print(lst)
#39. Reverse without .reverse()
rev = []
for i in range(len(lst)-1, -1, -1):
    rev.append(lst[i])
print(rev)
#40. Sort without .sort()
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]
print(lst)