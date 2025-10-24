#Funtion with default Arguments
#def greet(name,mesage="Welcome to Python!!"):
#    print(f"Hello {name},{mesage}")

#Calling function with both arguments
#greet("Vedant","Good Morning")
#greet("Rahul")

#def student_Info(name,age,course):
#   print(f"Hello {name},Age:{age},Course:{course}")

#student_Info(name="Vedant",age = 22 , course="Computer Science")

#student_Info(course="Maths",name="Jack",age = 22)

#def introduce(name,age,city):
#    print(f"My name is {name}, I am {age} years old, and I live in {city}")

#introduce("Sonal",22,"Nagpur")
#introduce("Rahul",21,"Pune")    

#def add_numbers(*args):
#    total = 0
#    for num in args:
#        total += num
#    return total

#print(add_numbers(2,3))
#print(add_numbers(1,2,3,4))
#print(add_numbers()) 

#def print_info(**kwargs):
#    for key, value in kwargs.items():
#        print(f"{key} : {value}")

#print_info(name = "Vedant", age = 22, city="Nagpur")
#print_info(course = "Python" , level = "Beginner")   

#add = lambda a,b: a+b
#print(add(30,20))

#greet = lambda name = "Guest" : f"Hello, {name}"
#print(greet())
#print(greet("Vedant"))

#power = lambda base, exp=2: base **exp
#print(power(3))
#print(power)

#Program to place an order with mixed arguments(Item,qty,*extras)

#prime_numbers = [2,3,5,7]
#result = type(prime_numbers)
#print(result)

#alph = ["a", "b", "c", "d"]
#ralph = reversed(alph)
#for x in ralph:
#  print(x)

#x = ('apple', 'banana', 'cherry')
#y = enumerate(x)
#print(list(y))

#a = ("John", "Charles", "Mike")
#b = ("Jenny", "Christy", "Monica")

#x = zip(a, b)
#print(list(x))