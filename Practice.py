# Q1. Check if number is a positive or negative.

# A = int(input("Enter any number"))  
# if A > 0:
#     print("The given number is Positive")
# else:
#     print("The given number is Negative")


# Q2. Check if a number is even or odd.

# A = int(input("Enter any Number: "))

# if(A % 2 ==0):
#     print("The given number is Even")
# else:
#     print("The given number is Odd")

#Q3. Find the largest number of two number.

# A = int(input("Enter the first number: "))
# B = int(input("Enter the second number: "))
# 4
# if(A > B):
#     print("A is greater than B")
# elif(B > A):
#     print("B is greater than A")
# else:
#     print("Both number are equal")

# A = int(input("Enter a number:"))

# if(A % 5 == 0):
#     print("Number is divisible by 5")
# else:
#     print("Number is not divisible by 5")    

#Q4. Grade checking using if-else 

# Marks = int(input("Enter your marks:"))

# if (Marks >= 90):
#     print("Your grade is A+")
# elif(Marks >= 80):
#     print("Your grade is A")
# elif(Marks >= 70):
#     print("Your grade is B")
# elif(Marks >= 60):
#     print("Your grade is C")
# elif(Marks >= 50):
#     print("Your grade is D")  
# elif(Marks >= 40):
#     print("Your grade is E")
# else:
#     print("You are Fail!!!")


#Q5 Check if the year is leap year

# year = int(input("Enter the year"))

# if(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("The given year is leap year")
# else:
#     print("The given is not a leap year")

#Q6. Check whether a character is a vowel or consonant.

# Char = str(input("Enter a String:"))

# if Char in 'aeiouAEIOU':
#     print('The character is a vowel')
# else:
#     print("The character is constant")  


# Q7 Simple Login system

# name = "Vedant"
# password = "12345"

# while True:
#     Name = input("Enter your Name: ")
#     Password = input("Enter your Password: ")
    
#     if Name == name and Password == password:
#         print("You have logged in successfully!!!")
#         break   
#     elif Password != password and Name==name:
#         print("Incorrect Password!!! Please Try Again.")
#     elif Name != name and Password==password:
#         print("Name is incorrect!!! Please try again later.")
#     else:
#         print("Incorrect Credentials!!! Please try again")    


#Write a program to display 100-200

# for i in range(100,201,1):
#     print(i)    

#Write a program to print sum of Natural numbers upto N.

# N = int(input("Enter a number: "))
# add = 0
# for i in range(1,N + 1,1):
#     add += i
# print(f"sum = {add}")

# Write a program to reverse a number

# n = int(input("Enter a number: "))
# temp = n 
# rev = 0
# count = len(str(n))

# for i in range(count):
#     digit = temp % 10
#     rev = rev * 10 + digit
#     temp = temp // 10

# print("The reversed number is " , rev)

#Menu driven program for calculator

#KHEVNA CODE

# a = int(input("Enter a number:"))
# b = int(input("Enter b number:"))

# while True:
#     print("Enter + , - , * , /, exit")
#     choice = input("Enter your choice:")

#     if choice=="+":
#         print(a+b)
#     elif choice=="-":
#         print(a-b)
#     elif choice=="*":
#         print(a*b)
#     elif choice=="/":
#         print(a/b)
#     elif choice=="exit":
#         print("Exiting...")
#         exit()
#     else:
#         print("Invalid choice")

# first_name = input("Enter your First_Name: ")
# last_name = input("Enter your Last_Name: ")

# full_name = first_name + " " + last_name

# print("First 4 Characters: " , full_name[0:4])
# print("Last 3 Characters: " , full_name[-3:])
# print("Characters from index 2 to 6: " , full_name[2:7])

# print("Lower Case: " , full_name.lower())
# print("Upper Case: " , full_name.upper())
# print("Remove WhiteSpace: " , full_name.strip())
# # print("Replace the letter: " , full_name.replace(v,V))
# print("Splitting of String: " , full_name.split())
# # print("Using of join: " , full_name.join(2))

# arr = [10, 20, 30, 40, 50, 60, 70, 80]
# print("Sorted Array:", arr)

# key = int(input("Enter the element to search: "))

# low = 0
# high = len(arr) - 1
# found = False

# while low <= high:
#     mid = (low + high) // 2 

#     if arr[mid] == key:
#         print(f"Element {key} found at index {mid}")
#         found = True
#         break
#     elif arr[mid] < key:
#         low = mid + 1
#     else:
#         high = mid - 1

# if not found:
#     print(f"Element {key} not found in the array.")

# my_list  = ['p','r','o','g','r','a','m']
# print("my_list[2,5]: " , my_list[2:5])
# print(my_list[2:-2])

# fruits = ['apple' , 'banana' , 'cherry']
# fruits.append('orange')
# print(fruits)

# marks = {'Physics':'67' , 'Chemistry': '72' , 'Math': '89'}
# element = marks.pop(72)
# print(element)

# for m in marks:
#     print(m)

# A = [[1,2,3],[4,5,6],[7,8,9]]
# B = [[9,8,7],[6,5,4],[3,2,1]]
# result = [[0,0,0],[0,0,0],[0,0,0]]

# for i in range(len(A)):
#     for j in range(len(A[0])):
#         result[i][j] = A[i][j] + B[i][j]

# print("Resultant matrix: ")
# for r in result:
#     print(r)        

# A = [[1,2],[3,4]]
# B = [[5,6],[7,8]]
# result = [[0,0],[0,0]]

# for i in range(len(A)):
#     for j in range(len(B[0])):
#         for k in range(len(B)):
#             result[i][j] += A[i][j] * B[k][j]

# print("Resultant Matrix: ")
# for r in result:
#     print(r)

def student_info(name, age, course):
    print(f"Name: {name}, Age: {age}, Course: {course}")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter Course: ")

student_info(name , age , course)