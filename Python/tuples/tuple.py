# A tuple is an ordered collection of elements that cannot be modified after creation.

# In simple words:
# - List = Mutable
# - Tuple = Immutable

numbers = (10, 20, 30, 40)

print(numbers)
print(numbers[0])
print(numbers[2])


# numbers[0] = 100 
# TypeError

print(numbers.count(20))
print(numbers.index(30))