# The range() function generates a sequence of numbers.
# range(start, stop, step)
for i in range(1,10):
  print(i)
# 1 2 3 4 5 6 7 8 9 
for i in range(1,10,2):
  print(i)
# 1 3 5 7 9 

# | Expression | Output |
# |---|---|
# | range(5) | 0, 1, 2, 3, 4 |
# | range(1, 6) | 1, 2, 3, 4, 5 |
# | range(2, 11, 2) | 2, 4, 6, 8, 10 |
# | range(5, 0, -1) | 5, 4, 3, 2, 1 |