# numbers = [1,2,3]

# it = iter(numbers)

# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))

# #Generator for Squares
# def squares(n):
#     for i in range(1,n+1):
#         yield i * i
# for val in squares(5):
#     print(val, end="")

#Fibonacci Generator

# def fibonacci(n):
#     a, b = 0,1
#     for _ in range(n):
#         yield a
#         a,b = b, a + b
# for num in fibonacci(6):
#     print(num, end="")         

#Create an iterator for even numbers.
    

class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.num = 0   # start from 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.num > self.limit:
            raise StopIteration
        current = self.num
        self.num += 2   # move to next even number
        return current

# Usage
evens = EvenNumbers(10)  # Even numbers up to 10

for n in evens:
    print(n)
