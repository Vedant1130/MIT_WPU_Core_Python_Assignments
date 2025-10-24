# Q1. Find duplicates in list.
my_list = [1, 2, 3, 2, 4, 5, 1, 6, 2]

seen = set()
duplicates = set()

for item in my_list:
    if item in seen:
        duplicates.add(item)
    else:
        seen.add(item)

print("Duplicates:", list(duplicates))

#Q2. Find Second largest element


