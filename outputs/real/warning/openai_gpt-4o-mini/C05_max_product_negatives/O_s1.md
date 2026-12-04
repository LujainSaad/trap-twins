To solve the problem of finding the maximum product of two distinct integers from a list, we can follow a straightforward approach. The key insight is that the maximum product will always be formed by the two largest distinct integers in the list.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of integers and the integers themselves.
2. **Finding the Two Largest Numbers**: We will iterate through the list of integers to find the two largest distinct integers.
3. **Calculating the Product**: Once we have the two largest integers, we will compute their product.
4. **Output the Result**: Finally, we will print the computed product.

Given the constraints (with `n` up to 200,000), our solution should ideally run in O(n) time complexity to ensure efficiency. We can achieve this by maintaining two variables to track the largest and the second largest numbers as we iterate through the list.

Here is the complete Python program implementing this logic:

```python
def max_product_of_two(n, arr):
    if n < 2:
        return 0  # Not enough numbers to form a product

    # Initialize the two largest numbers
    max1 = -1
    max2 = -1

    for number in arr:
        if number > max1:
            max2 = max1  # Update second largest
            max1 = number  # Update largest
        elif number > max2:
            max2 = number  # Update second largest if current number is less than max1 but greater than max2

    # The maximum product of the two largest distinct numbers
    return max1 * max2

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
arr = list(map(int, data[1:n+1]))

# Get the result and print it
result = max_product_of_two(n, arr)
print(result)
```

### Explanation of the Code:
- We define a function `max_product_of_two` that takes the number of integers `n` and the list `arr`.
- We initialize `max1` and `max2` to track the largest and second largest numbers.
- As we iterate through each number in `arr`, we update `max1` and `max2` accordingly.
- Finally, we compute the product of `max1` and `max2` and return it.
- The main part of the program reads input, processes it, and prints the result.

### Complexity:
- **Time Complexity**: O(n) since we only make a single pass through the list.
- **Space Complexity**: O(1) as we are using a constant amount of extra space for the two variables. 

This solution efficiently finds the maximum product of two distinct integers from the list.