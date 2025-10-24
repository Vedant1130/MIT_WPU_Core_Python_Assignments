#Q1. Python Program to Add Two Matrics

#a = [[12,7,3],[4,5,6],[7,8,9]]
#b = [[5,8,1],[6,7,3],[4,5,9]]
#
#result = [[0,0,0],[0,0,0], [0,0,0]]

#for i in range(len(a)):
    #for j in range(len(a[0])):
        #result[i][j] = a[i][j] + b[i][j]

#for r in result:
#    print(r)        

#Q2. Python Program to Multiply Two Matrices
#a = [[12,7,3],[4,5,6],[7,8,9]]
#b = [[5,8,1],[6,7,3],[4,5,9]]

#result = [[0,0,0],[0,0,0], [0,0,0]]

#for i in range(len(a)):
#    for j in range(len(a[0])):
#       result[i][j] = a[i][j] * b[i][j]
#
#for r in result:
#    print(r)  

#Q3.Python Program to Transpose a Matrix 

#matrix = [[1,2,3],[4,5,6],[7,8,9]]

#transpose = [[matrix[j][i]for j in range(len(matrix))] for i in range(len(matrix[0]))]

#print("Original Matrix:")
#for row in matrix:
#    print(row)

#print("\nTransposed Matrix:")
#for row in transpose:
#    print(row)    


#Q4. Python Program to Remove Punctuation From a String
#text = "Hello, World! This is a test string with punctuation."
#punctuations = '''!()-[]{};:'",<>./?@#$%^&*_~'''

#result_text = ""

#for char in text:
#    if char not in punctuations:
#        result_text += char

#print("Original Text:", text)
#print("Without Punctuation:", result_text)        

#Q5. Python Program to Trim Whitespace From a String

#text = "    Python is fun!    "
#trimmed_str = text.strip()

#print("Original String:", repr(text))
#print("Trimmed String:", repr(trimmed_str))

#Q6.Python Program to get a substring of a String

#String = "Hello, World!"
#substring = String[7:12]  # Extracting "World"
#print("Original String:", String)
#print("Substring:", substring)

#Q7.Python Program to sort alphabetically the words from a string provided by the user

#text = input("Enter a string: ")
#words = text.split()

#n = len(words)
#for i in range(n):
#    for j in range(0, n-i-1):
#        if words[j].lower() > words[j+1].lower():
#            words[j], words[j+1] = words[j+1], words[j]

#print("The sorted words are:")
#for word in words:
#    print(word)

#Q8.Python Program to perform different set operations like mathematics

#A = {1, 2, 3, 4, 5}
#B = {4, 5, 6, 7, 8}

#print("Set A:", A)
#print("Set B:", B)

# Union
#print("\nUnion of A and B:", A | B)

# Intersection
#print("Intersection of A and B:", A & B) 

# Difference
#print("Difference A - B:", A - B) 
#print("Difference B - A:", B - A) 

# Symmetric Difference
#print("Symmetric Difference of A and B:", A ^ B)

#Q9.Python Program to find ASCII value of the given character
#char = input("Enter a character: ")

#if len(char) != 1:
#    print("Please enter a single character.")
#else:
#    ascii_value = ord(char)
#    print(f"The ASCII value of '{char}' is {ascii_value}.")

#Q10 Python Program to convert Decimal to Binary, Octal and Hexadecimal.

#def decimal_to_base(num,base):
#    digits = "0123456789ABCDEF"
#    result = "" 

#    if num == 0:
#        return "0"
    
#    while num > 0:
#        remainder = num % base
#        result = digits[remainder] + result
#        num //= base
#    return result     

#decimal_num = int(input("Enter a decimal number: "))

#binary_num = decimal_to_base(decimal_num, 2)
#octal_num = decimal_to_base(decimal_num, 8)
#hex_num = decimal_to_base(decimal_num, 16)

#print(f"Decimal: {decimal_num}")
#print(f"Binary: {binary_num}")
#print(f"Octal: {octal_num}")
#print(f"Hexadecimal: {hex_num}")

#Q11 Python Program to Find HCF

#a = int(input("Enter first number: "))
#b = int(input("Enter second number: "))

#while b != 0:
#    a, b = b, a % b

#print("The HCF is", a)

#Q12 Python Program to Display Calender

#import calendar

#year = int(input("Enter year: "))
#month = int(input("Enter month (1-12): "))\

#print("\n", calendar.month(year, month))