# ==========================================================
# PYTHON STRING FORMATTING & TYPE CASTING PRACTICE
# 40 QUESTIONS WITH SOLUTIONS
# ==========================================================

# ----------------------------------------------------------
# Q1. Create a string variable called name and print it.
# ----------------------------------------------------------
name = "Ravi"
print(name)

# ----------------------------------------------------------
# Q2. Concatenate first name and last name.
# ----------------------------------------------------------
first_name = "Ravi"
last_name = "Kumar"

full_name = first_name + " " + last_name
print(full_name)

# ----------------------------------------------------------
# Q3. Concatenate two strings without space.
# ----------------------------------------------------------
a = "Hello"
b = "World"

result = a + b
print(result)

# ----------------------------------------------------------
# Q4. Add a space between two strings.
# ----------------------------------------------------------
a = "Hello"
b = "World"

result = a + " " + b
print(result)

# ----------------------------------------------------------
# Q5. Repeat a string 5 times.
# ----------------------------------------------------------
text = "Python "

result = text * 5
print(result)

# ----------------------------------------------------------
# Q6. Convert integer to string using str().
# ----------------------------------------------------------
age = 25

result = str(age)

print(result)
print(type(result))

# ----------------------------------------------------------
# Q7. Why does this fail?
#
# age = 25
# print("Age: " + age)
#
# Because string and integer cannot be concatenated directly.
# ----------------------------------------------------------
age = 25

print("Age: " + str(age))

# ----------------------------------------------------------
# Q8. Use f-string to print name.
# ----------------------------------------------------------
name = "Ravi"

print(f"My name is {name}")

# ----------------------------------------------------------
# Q9. Use f-string with age.
# ----------------------------------------------------------
age = 25

print(f"My age is {age}")

# ----------------------------------------------------------
# Q10. Use multiple variables in f-string.
# ----------------------------------------------------------
name = "Ravi"
age = 25

print(f"My name is {name} and I am {age} years old")

# ----------------------------------------------------------
# Q11. Add two numbers and show result using f-string.
# ----------------------------------------------------------
a = 10
b = 20

print(f"Sum = {a + b}")

# ----------------------------------------------------------
# Q12. Convert string to integer.
# ----------------------------------------------------------
num = "100"

result = int(num)

print(result)
print(type(result))

# ----------------------------------------------------------
# Q13. Convert string to float.
# ----------------------------------------------------------
price = "99.99"

result = float(price)

print(result)
print(type(result))

# ----------------------------------------------------------
# Q14. Convert integer to float.
# ----------------------------------------------------------
num = 10

result = float(num)

print(result)

# ----------------------------------------------------------
# Q15. Convert float to integer.
# ----------------------------------------------------------
num = 12.75

result = int(num)

print(result)
# Decimal part removed

# ----------------------------------------------------------
# Q16. Convert integer to string.
# ----------------------------------------------------------
num = 500

result = str(num)

print(result)

# ----------------------------------------------------------
# Q17. Print data type before and after conversion.
# ----------------------------------------------------------
num = "50"

print(type(num))

num = int(num)

print(type(num))

# ----------------------------------------------------------
# Q18. Use format() method.
# ----------------------------------------------------------
name = "Ravi"

print("Welcome {}".format(name))

# ----------------------------------------------------------
# Q19. Use format() with two values.
# ----------------------------------------------------------
name = "Ravi"
age = 25

print("Name: {}, Age: {}".format(name, age))

# ----------------------------------------------------------
# Q20. Use numbered placeholders.
# ----------------------------------------------------------
name = "Ravi"
city = "Hyderabad"

print("{0} lives in {1}".format(name, city))

# ----------------------------------------------------------
# Q21. Convert string number and add.
# ----------------------------------------------------------
a = "10"
b = "20"

result = int(a) + int(b)

print(result)

# ----------------------------------------------------------
# Q22. Without conversion.
# ----------------------------------------------------------
a = "10"
b = "20"

result = a + b

print(result)
# 1020

# ----------------------------------------------------------
# Q23. Convert float string and multiply.
# ----------------------------------------------------------
price = "10.5"

print(float(price) * 2)

# ----------------------------------------------------------
# Q24. Display name in uppercase using f-string.
# ----------------------------------------------------------
name = "ravi"

print(f"{name.upper()}")

# ----------------------------------------------------------
# Q25. Display name length using f-string.
# ----------------------------------------------------------
name = "Python"

print(f"Length = {len(name)}")

# ----------------------------------------------------------
# Q26. Format decimal to 2 digits.
# ----------------------------------------------------------
num = 10.56789

print(f"{num:.2f}")

# ----------------------------------------------------------
# Q27. Format decimal to 3 digits.
# ----------------------------------------------------------
num = 15.987654

print(f"{num:.3f}")

# ----------------------------------------------------------
# Q28. Show percentage.
# ----------------------------------------------------------
marks = 89

print(f"Percentage = {marks}%")

# ----------------------------------------------------------
# Q29. Create greeting message.
# ----------------------------------------------------------
name = "Ravi"

message = f"Hello {name}, Welcome!"

print(message)

# ----------------------------------------------------------
# Q30. Convert boolean to string.
# ----------------------------------------------------------
status = True

result = str(status)

print(result)

# ----------------------------------------------------------
# Q31. Convert integer input from user.
# ----------------------------------------------------------
number = int(input("Enter number: "))

print(number)

# ----------------------------------------------------------
# Q32. Take two numbers and add.
# ----------------------------------------------------------
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Sum = {a+b}")

# ----------------------------------------------------------
# Q33. Take float input.
# ----------------------------------------------------------
price = float(input("Enter price: "))

print(price)

# ----------------------------------------------------------
# Q34. Display square using f-string.
# ----------------------------------------------------------
num = 5

print(f"Square of {num} is {num**2}")

# ----------------------------------------------------------
# Q35. Display cube using f-string.
# ----------------------------------------------------------
num = 3

print(f"Cube of {num} is {num**3}")

# ----------------------------------------------------------
# Q36. Convert string to list.
# ----------------------------------------------------------
text = "Python"

result = list(text)

print(result)

# ----------------------------------------------------------
# Q37. Convert tuple to string using join.
# ----------------------------------------------------------
letters = ('P', 'y', 't', 'h', 'o', 'n')

result = "".join(letters)

print(result)

# ----------------------------------------------------------
# Q38. Format currency value.
# ----------------------------------------------------------
amount = 2500

print(f"₹{amount}")

# ----------------------------------------------------------
# Q39. Display multiple calculations.
# ----------------------------------------------------------
a = 10
b = 5

print(f"Addition = {a+b}")
print(f"Subtraction = {a-b}")
print(f"Multiplication = {a*b}")
print(f"Division = {a/b}")

# ----------------------------------------------------------
# Q40. Mini Student Profile Generator.
# ----------------------------------------------------------
name = "Ravi"
age = 25
city = "Hyderabad"

print(f"""
Student Details
---------------
Name : {name}
Age  : {age}
City : {city}
""")