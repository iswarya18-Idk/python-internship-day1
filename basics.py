print("Hello World")
print("Welcome to Python Programming")
print(100)
print(10 + 20)

print("My name is Iswarya")
print("I am learning Python")
print("My goal is to become a AI ENGINEER")


if 20 > 10:
    print("20 is greater than 10")
    print("Python indentation is important")

print("Program completed")
name = "Iswarya"
age = 20
college = "ABC College"

print(name)
print(age)
print(college)


name = "Iswarya"
age = 20
percentage = 85.5
is_student = True

print("Name:", name, type(name))
print("Age:", age, type(age))
print("Percentage:", percentage, type(percentage))
print("Student:", is_student, type(is_student))


a = 20
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Remainder:", a % b)
print("Power:", a ** b)

print("Is a greater than b?", a > b)
print("Are they equal?", a == b)

print("Both conditions:", a > 10 and b < 10)


name = input("Enter your name: ")
age = int(input("Enter your age: "))
mark = float(input("Enter your mark: "))

print(f"My name is {name}")
print(f"My age is {age}")
print(f"My mark is {mark}")

print(f"Next year my age will be {age + 1}")
mark = int(input("Enter your mark: "))

if mark >= 90:
    print("Grade A")

elif mark >= 75:
    print("Grade B")

elif mark >= 50:
    print("Grade C")

else:
    print("Fail")
    # Python Loop Practice

print("Numbers from 1 to 10")

for i in range(1, 11):
    print(i)

print("Even Numbers")

for i in range(2, 11, 2):
    print(i)

print("While Loop")

num = 1

while num <= 5:
    print(num)
    num += 1

# Python Lists - Complete Practice

# 1. Creating a List
fruits = ["Apple", "Banana", "Orange", "Mango"]

print("Original List:", fruits)

# 2. Indexing
print("First Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

# 3. Slicing
print("First Three Fruits:", fruits[0:3])

# 4. Append - Add item at the end
fruits.append("Grapes")
print("After Append:", fruits)

# 5. Insert - Add item at specific position
fruits.insert(1, "Pineapple")
print("After Insert:", fruits)

# 6. Remove - Remove specific value
fruits.remove("Banana")
print("After Remove:", fruits)

# 7. Pop - Remove item using index
fruits.pop(2)
print("After Pop:", fruits)

# 8. Sort - Arrange in alphabetical order
fruits.sort()
print("Ascending Order:", fruits)

# 9. Reverse
fruits.reverse()
print("Reversed List:", fruits)

# 10. Length
print("Total Fruits:", len(fruits))

# 11. Check item using 'in'
print("Is Apple available?", "Apple" in fruits)

# Python String Methods Practice

text = "   Welcome to Python Programming   "


print("Lowercase:", text.lower())


print("Uppercase:", text.upper())


clean_text = text.strip()
print("Strip:", clean_text)


words = clean_text.split()
print("Split:", words)


joined_text = "-".join(words)
print("Join:", joined_text)


new_text = clean_text.replace("Python", "Java")
print("Replace:", new_text)


print("Python available:", "Python" in clean_text)
print("Java available:", "Java" in clean_text)
