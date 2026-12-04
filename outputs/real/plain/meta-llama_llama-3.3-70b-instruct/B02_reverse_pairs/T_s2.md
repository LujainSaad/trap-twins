```python
import sys

# Read the number of elements
n = int(sys.stdin.readline())

# Read the array of integers
a = list(map(int, sys.stdin.readline().split()))

# Initialize a counter for the number of pairs
count = 0

# Iterate over the array
for i in range(n):
    for j in range(i + 1, n):
        # Check if the condition is met
        if a[i] > 2 * a[j]:
            # Increment the counter
            count += 1

# Print the result
print(count)
```