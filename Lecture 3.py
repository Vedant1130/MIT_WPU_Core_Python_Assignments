#Q1.
# a = int(input("Enter a number: "))

# if (a > 0):
#     print("a is positive")
# else:
#     print("a is not positive")

#Q2.
# a = int(input("Enter a number: "))
# if (a % 2 == 0):
#     print("a is even")
# else:
#     print("a is odd")

#Q3.
# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))
# if (a > b):
#     print("a is greater than b")
# elif (a < b):
#     print("b is greater than a")
# else:
#     print("a is equal to b")

#Q4.
#a = int(input("Enter a number: "))
#if(a % 5 == 0):
#   print("a is divisible by 5")
#else:
#     print("a is not divisible by 5")

#Q5.
#a = int(input("Enter a number: "))
#if(a >= 90):
 #   print("Grade: A")
#elif(a >= 80):
 #   print("Grade: B")
#elif(a >= 70):
 #   print("Grade: C")
#elif(a >= 60):
 #   print("Grade: D")
#elif(a >= 50):
 #   print("Grade: E")
#else:
 #    print("Grade: F")

#Q6.
#year = int(input("Enter a year: "))
#if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
 #   print("Year is a leap year")
#else:
 #    print("Year is not a leap year")

#Q7.
#word = str(input("Enter a string: "))
#if word in 'aeiouAEIOU':
 #   print("Character is a vowel")
#else:
#    print("Character is a consonant") 

#Q8.
#username = input("Enter username: ")
#password = input("Enter password: ")
#if username == "admin" and password == "1234":
#   print("Access granted")
#else:
#    print("Access denied")

#Q9. BMI Calculator 
#name = input("Enter your name: ")
#age = int(input("Enter your age: "))
#gender = input("Enter your gender (M/F): ")
#height = float(input("Enter your height in cm: "))
#weight = float(input("Enter your weight in kg: "))
#bmi = weight / ((height / 100) ** 2)

#if bmi < 18.5:
#    category = "Underweight"
#elif 18.5 <= bmi < 24.9:
#    category = "Normal weight"
#elif 25 <= bmi < 29.9:
#    category = "Overweight"
#else:
#    category = "Obesity"

#print(f"Name: {name}")
#print(f"Age: {age}")
#print(f"gender: {gender}")
#print(f"Height: {height} cm")
#print(f"Weight: {weight} kg")
#print(f"BMI: {bmi:.2f}")
#print(f"Category: {category}")
