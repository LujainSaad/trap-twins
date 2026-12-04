Here's a complete Python program that solves the problem of finding the maximum product of two integers from a given list. The program reads from standard input and outputs the maximum product.

```python
def max_product_of_two(n, numbers):
    # Sort the numbers to easily find the two largest and two smallest
    numbers.sort()
    
    # The maximum product can be either:
    # 1. The product of the two largest numbers
    max1 = numbers[-1]
    max2 = numbers[-2]
    max_product1 = max1 * max2
    
    # 2. The product of the two smallest numbers (which could be negative)
    min1 = numbers[0]
    min2 = numbers[1]
    max_product2 = min1 * min2
    
    # The result is the maximum of the two products calculated
    return max(max_product1, max_product2)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n = int(data[0])
numbers = list(map(int, data[1].split()))

# Calculate and print the maximum product
result = max_product_of_two(n, numbers)
print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of integers `n`, and the second line contains the integers themselves.
  
2. **Sorting**: The list of integers is sorted. This allows easy access to the two largest and two smallest numbers.

3. **Calculating Products**:
   - The maximum product can be obtained by multiplying the two largest numbers.
   - Alternatively, if both numbers are negative, their product could be positive and larger than the product of two positive numbers. Hence, the product of the two smallest numbers is also calculated.

4. **Output**: The program prints the maximum of the two products calculated.

This solution is efficient with a time complexity of O(n log n) due to sorting, which is suitable given the constraints.