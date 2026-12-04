```python
import sys

# Read the number of integers
n = int(sys.stdin.readline().strip())

# Read the integers
numbers = list(map(int, sys.stdin.readline().strip().split()))

# Sort the integers in descending order
numbers.sort(reverse=True)

# Calculate the maximum product
max_product = max(numbers[0] * numbers[1], numbers[-1] * numbers[-2])

# Print the maximum product
print(max_product)
```