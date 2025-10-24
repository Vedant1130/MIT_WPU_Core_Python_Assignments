#Regular Expression
#Find the strings that do not start with vowel
# def Not_from_Vowel(Strings):
#     pattern = r'^[aeiouAEIOU]'

# Validate that String starts with "P" and ends with end "n".

# import re

# pattern = '^a...s$'

# string = "Try to earn while you learn"
# obj = findall("earn",string)
# print(obj)

# string ="B-2 Shankheswar Nagar Nr Bileshwar Mahadev 390011"
# obj = findall(r"[2-9]", string)
# print(obj)

# mystr = "Welcome to Tutorials Teacher"
# obj1 = match("We",mystr)
# print(obj1)
# obj2 = match("teacher",mystr)
# print(obj2)

# from re import search

# string = '39801 356, 2102 1111'
# pattern = '(\d{3}) (\d{2})'
# match = re.search(pattern,string)

# if match:
#     print(match.group())
# else:
#     print("Pattern not found")
# text = "Learning Python with regex is fun!"

# pattern = re.search(r"Python",text)

# if pattern:
#     print("Matched word: " , pattern.group())
#     print("Start Index: " , pattern.start())
#     print("End Index: " , pattern.end())
#     print("Span (start,end): " , pattern.span())
# else:
#     print("No Match Found")    

# string = "Try to earn while you learn"
# obj = search("earn",string)
# print(obj)
# print(obj.start(),obj.end(),obj.group())

import re

# obj = findall(r"\w*",'Fly in the Sky')
# print(obj)
# for word in obj:
#     obj = search(r"[aeiou]", word)
#     if word!='' and obj==None:
#         print(word)

# string = "Tru to earn while you learn"
# it = re.finditer("earn",string)
# for match in it:
#     print(match.span())

# string = "Flat is better than nested. Sparse is better tham dense."
# words = re.split(r' ' , string)
# print(words)

# pattern = re.compile(r'[aeiou]')
# string = "Flat is better than nested. Sparse is better tham dense."
# words = re.split(r'',string)
# for word in words:
#     print(word,pattern.match(word))

# txt = "The rain in Spain"
# x = re.sub("\s","9",txt)
# print(x)
# pswd = input("Enter a Valid Password: ")
# regex = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,18}$"
# match_re = re.compile(regex)
# res = re.search(match_re , pswd)

# if res:
#     print("Valid Password")
# else:
#     print("Invalid Password")    

#Extract all email addresses from a text.
