arr = [1, 2, 2, 3, 3, 3, 4]

freq = {}

for num in arr:
    freq[num] = freq.get(num, 0) + 1

print(freq)

# Explanation:
# - get(num, 0) returns the current count.
# - If the number doesn't exist, it returns 0.
# - We increment its frequency by 1.