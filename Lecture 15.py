# Q1 Write a program that:
# Takes employee name , basic salary.
# Calculates HRA = 20% of basic, DA = 10 % of basic.
# Gross Salary = Basic + HRA + DA
# Displays Salary slip

# name = input("Enter Employee Name: ")
# Basic_Salary = float(input("Enter Basic Salary: "))
# hra = 0.20 * Basic_Salary
# da = 0.10 * Basic_Salary
# gross_salary = Basic_Salary + hra + da

# print("\n------ Salary Slip ------")
# print(f"Employee Name : {name}")
# print(f"Basic Salary  : {Basic_Salary:.2f}")
# print(f"HRA (20%)     : {hra:.2f}")
# print(f"DA (10%)      : {da:.2f}")
# print(f"Gross Salary  : {gross_salary:.2f}")
# print("-------------------------")

# Q2 A school wants to calculate results for students based on marks in 3 Subjects. Write a Python Program to:
# Take input of student name and marks in 3 subjects.
# Calculate total marks and percentage
# Assign Grade:
# A: >= 75%
# B: 60-74%
# C: 40-59%
# Fail: < 40%
#Display student result in clean format
# name = input("Enter student name: ")
# m1 = float(input("Enter marks in Subject 1: "))
# m2 = float(input("Enter marks in Subject 2: "))
# m3 = float(input("Enter marks in Subject 3: "))

# total = m1 + m2 + m3
# percentage = total / 3

# if percentage >= 75:
#     grade = "A"
# elif percentage >= 60:
#     grade = "B"
# elif percentage >= 40:
#     grade = "C"
# else:
#     grade = "Fail"

# print("\n------ Student Result ------")
# print(f"Student Name : {name}")
# print(f"Subject 1    : {m1}")
# print(f"Subject 2    : {m2}")
# print(f"Subject 3    : {m3}")
# print(f"Total Marks  : {total}")
# print(f"Percentage   : {percentage:.2f}%")
# print(f"Grade        : {grade}")
# print("-----------------------------")

#Create an ATM system where:
#User enters PIN(1234 us correct).
#Show balance, deposit, withdraw options.
#Update balance after each transaction.

# Simple ATM System

# Initial Balance
# balance = 10000  
# correct_pin = "1234"

# # PIN Verification
# pin = input("Enter your 4-digit PIN: ")

# if pin == correct_pin:
#     print("\nLogin Successful")
    
#     while True:
#         print("\n====== ATM Menu ======")
#         print("1. Check Balance")
#         print("2. Deposit Money")
#         print("3. Withdraw Money")
#         print("4. Exit")
        
#         choice = input("Enter your choice (1-4): ")
        
#         if choice == "1":
#             print(f"\nYour Balance: {balance:.2f}")
        
#         elif choice == "2":
#             amount = float(input("Enter amount to deposit: "))
#             if amount > 0:
#                 balance += amount
#                 print(f" {amount:.2f} deposited successfully.")
#                 print(f" Updated Balance: {balance:.2f}")
#             else:
#                 print("Invalid deposit amount.")
        
#         elif choice == "3":
#             amount = float(input("Enter amount to withdraw: "))
#             if 0 < amount <= balance:
#                 balance -= amount
#                 print(f" {amount:.2f} withdrawn successfully.")
#                 print(f" Updated Balance: {balance:.2f}")
#             else:
#                 print("Insufficient balance or invalid amount.")
        
#         elif choice == "4":
#             print("\nThank you for using ATM. Goodbye! ")
#             break
        
#         else:
#             print(" Invalid choice. Please try again.")

# else:
#     print(" Incorrect PIN. Access Denied.")

# Library charges a fine if the book is returned late:
# 0-5 days: Rs.2/day
# 6-10 days: Rs.3/day
# 10 days: Rs.5/day
# "No fine" if returned on time
# Write a program to calculate fine

# Program to calculate library fine

# days = int(input("Enter number of days late: "))

# if days <= 0:
#     fine = 0
#     message = "No fine. Book returned on time "
# elif days <= 5:
#     fine = days * 2
#     message = f"Fine is Rs.{fine} (Rs.2 per day)"
# elif days <= 10:
#     fine = (5 * 2) + ((days - 5) * 3) 
#     message = f"Fine is Rs.{fine} (Rs.2 for first 5 days + Rs.3 per day after 5 days)"
# else:
#     fine = (5 * 2) + (5 * 3) + ((days - 10) * 5)  
#     message = f"Fine is Rs.{fine} (Rs.5 per day after 10 days)"
    
# # Display result
# print("\n------ Library Fine ------")
# print(f"Days Late : {days}")
# print(f"{message}")
# print("--------------------------")

# Quiz System
# Ask 5 multiple-choice questions
# Count how many answer are correct
# Display final score
# question with options
# Display correct answer after each question

# Simple Quiz System

# Questions, options, and answers
# questions = [
#     {
#         "question": "1) What is the capital of India?",
#         "options": ["A) Mumbai", "B) New Delhi", "C) Kolkata", "D) Chennai"],
#         "answer": "B"
#     },
#     {
#         "question": "2) Which planet is known as the Red Planet?",
#         "options": ["A) Earth", "B) Venus", "C) Mars", "D) Jupiter"],
#         "answer": "C"
#     },
#     {
#         "question": "3) Who is known as the Father of the Nation in India?",
#         "options": ["A) Jawaharlal Nehru", "B) Subhas Chandra Bose", "C) Mahatma Gandhi", "D) Bhagat Singh"],
#         "answer": "C"
#     },
#     {
#         "question": "4) What is the national animal of India?",
#         "options": ["A) Lion", "B) Tiger", "C) Elephant", "D) Peacock"],
#         "answer": "B"
#     },
#     {
#         "question": "5) Which gas do humans need to survive?",
#         "options": ["A) Carbon Dioxide", "B) Oxygen", "C) Nitrogen", "D) Helium"],
#         "answer": "B"
#     }
# ]

# score = 0

# # Loop through questions
# for q in questions:
#     print("\n" + q["question"])
#     for opt in q["options"]:
#         print(opt)
    
#     user_ans = input("Enter your answer (A/B/C/D): ").strip().upper()
    
#     if user_ans == q["answer"]:
#         print("Correct!")
#         score += 1
#     else:
#         print(f" Wrong! The correct answer is {q['answer']}")
        
# # Final Score
# print("\n====== Quiz Finished ======")
# print(f"Your Final Score: {score} / {len(questions)}")
# print("===========================")

# Shopping Cart Program with User Input

# Cart will store tuples in format (item_name, quantity, price)
# cart = []

# def add_item(item_name, quantity, price):
#     cart.append((item_name, quantity, price))

# def display_cart():
#     if not cart:
#         print("Cart is empty.")
#     else:
#         print("\nItems in Cart:")
#         for item in cart:
#             print(f"Item: {item[0]}, Quantity: {item[1]}, Price: {item[2]}")

# def calculate_total():
#     total = sum(qty * price for _, qty, price in cart)
#     if total > 1000:
#         discount = total * 0.10
#         total -= discount
#         print(f"\nDiscount applied: Rs {discount:.2f}")
#     print(f"Total Bill: Rs {total:.2f}")

# # --- Main Program ---
# print("Welcome to Shopping Cart!")
# print("Enter items (type 'done' when finished):")

# while True:
#     item_name = input("\nEnter item name (or 'done' to finish): ")
#     if item_name.lower() == "done":
#         break
#     try:
#         quantity = int(input("Enter quantity: "))
#         price = float(input("Enter price per item: "))
#         add_item(item_name, quantity, price)
#     except ValueError:
#         print("Invalid input, please try again.")

# # Display final cart and total
# display_cart()
# calculate_total()

# Employee Records Program

# Dictionary to store employees
# employees = {}

# def add_employee():
#     name = input("Enter employee name: ")
#     age = int(input("Enter age: "))
#     dept = input("Enter department: ")
#     salary = float(input("Enter salary: "))
#     employees[name] = {"Age": age, "Department": dept, "Salary": salary}
#     print(f"Employee {name} added successfully!")

# def update_salary():
#     name = input("Enter employee name to update salary: ")
#     if name in employees:
#         new_salary = float(input("Enter new salary: "))
#         employees[name]["Salary"] = new_salary
#         print(f"Salary updated for {name}.")
#     else:
#         print("Employee not found.")

# def search_employee():
#     name = input("Enter employee name to search: ")
#     if name in employees:
#         print(f"Record found: {employees[name]}")
#     else:
#         print("Employee not found.")

# def delete_employee():
#     name = input("Enter employee name to delete: ")
#     if name in employees:
#         del employees[name]
#         print(f"Employee {name} deleted successfully.")
#     else:
#         print("Employee not found.")

# def display_all():
#     if not employees:
#         print("No employee records found.")
#     else:
#         print("\nAll Employees:")
#         for name, details in employees.items():
#             print(f"Name: {name}, Age: {details['Age']}, Department: {details['Department']}, Salary: {details['Salary']}")

# # --- Main Menu ---
# while True:
#     print("\nEmployee Management System")
#     print("1. Add Employee")
#     print("2. Update Salary")
#     print("3. Search Employee")
#     print("4. Delete Employee")
#     print("5. Display All Employees")
#     print("6. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         add_employee()
#     elif choice == "2":
#         update_salary()
#     elif choice == "3":
#         search_employee()
#     elif choice == "4":
#         delete_employee()
#     elif choice == "5":
#         display_all()
#     elif choice == "6":
#         print("Exiting program. Goodbye!")
#         break
#     else:
#         print("Invalid choice, try again.")


# 8.COVID Vaccination Data(Safe , Dictionary)
# A health department store vaccinated people in sets based on vaccine type: Covaxin,
# Covishield. Write a Python Program to:
# Find people who took both vaccines(intersection)
# Find people who took only vaccine(difference)
# Count total vaccinated population.

# vaccination_data = {}


# for vaccine in ["Covaxin", "Covishield"]:
#     people = input(f"Enter names of people who took {vaccine} (separated by commas): ")
#     vaccination_data[vaccine] = set(name.strip() for name in people.split(",") if name.strip())

# covaxin = vaccination_data["Covaxin"]
# covishield = vaccination_data["Covishield"]

# # 1. People who took both vaccines (intersection)
# both_vaccines = covaxin & covishield
# print("\nPeople who took both vaccines:", both_vaccines if both_vaccines else "None")

# # 2. People who took only one vaccine (difference)
# only_covaxin = covaxin - covishield
# only_covishield = covishield - covaxin
# print("People who took only Covaxin:", only_covaxin if only_covaxin else "None")
# print("People who took only Covishield:", only_covishield if only_covishield else "None")

# # 3. Total vaccinated population (union)
# total_vaccinated = covaxin | covishield
# print("Total vaccinated population:", total_vaccinated)
# print("Count of total vaccinated people:", len(total_vaccinated))

#10. Weather Report

# Store temperature data of 7 days in a list.
# Calculate average, maximum, and minimum temperature.
# Display summary in neat format.

# temperatures = [32, 30, 35, 33, 31, 29, 34]  

# # Calculations
# average_temp = sum(temperatures) / len(temperatures)
# max_temp = max(temperatures)
# min_temp = min(temperatures)

# # Display Summary
# print("=== Weekly Weather Report ===")
# for i, temp in enumerate(temperatures, start=1):
#     print(f"Day {i}: {temp}°C")

# print("\n--- Summary ---")
# print(f"Average Temperature: {average_temp:.2f}°C")
# print(f"Maximum Temperature: {max_temp}°C")
# print(f"Minimum Temperature: {min_temp}°C")

# Movie Ticket Booking System
# Maintain a dictionary of movies with available seats.{"Movie":"Dashavatar","Seats":50}
# Funtions:
# Show available movies
# 
#

