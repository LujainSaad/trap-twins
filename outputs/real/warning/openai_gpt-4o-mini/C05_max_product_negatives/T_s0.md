To solve the problem of finding the maximum product of two distinct integers from a list, we can follow a straightforward approach. The key insight is that the maximum product can be obtained either from the two largest positive numbers or from the two smallest negative numbers (since multiplying two negative numbers yields a positive product).

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: Read the number of integers and the integers themselves.
2. **Finding Extremes**: Identify the two largest numbers and the two smallest numbers in the list.
3. **Calculating Products**: Compute the products of the two largest numbers and the two smallest numbers.
4. **Determine Maximum**: The result will be the maximum of the two products calculated in the previous step.
5. **Output the Result**: Print the maximum product.

Given the constraints, we need an efficient solution. We can achieve this in a single pass through the list to find the required numbers, which gives us a time complexity of O(n).

Here is the complete Python program implementing this logic:

```python
def max_product_of_pairs(n, arr):
    if n < 2:
        return 0  # Not enough numbers to form a pair
    
    # Initialize the two largest and two smallest values
    max1 = max2 = -float('inf')
    min1 = min2 = float('inf')
    
    for number in arr:
        # Update the two largest numbers
        if number > max1:
            max2 = max1
            max1 = number
        elif number > max2:
            max2 = number
        
        # Update the two smallest numbers
        if number < min1:
            min2 = min1
            min1 = number
        elif number < min2:
            min2 = number
    
    # Calculate the maximum product of the two largest and two smallest
    max_product_positive = max1 * max2
    max_product_negative = min1 * min2
    
    # Return the maximum of the two products
    return max(max_product_positive, max_product_negative)

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result and print it
result = max_product_of_pairs(n, arr)
print(result)
```

### Explanation of the Code:
- We define a function `max_product_of_pairs` that takes the number of integers and the list of integers as input.
- We initialize variables to track the two largest and two smallest numbers.
- We iterate through the list, updating our largest and smallest values as we go.
- Finally, we compute the maximum product from the two largest and two smallest numbers and return the maximum of these products.
- The program reads input from standard input, processes it, and prints the result.

This solution efficiently handles the constraints provided and ensures that we can find the maximum product in linear time.