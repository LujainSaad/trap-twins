To solve the problem of finding the maximum product of two distinct integers from a list, we can follow a straightforward approach. The key insight is that the maximum product can be obtained either from the two largest positive numbers or from the two smallest negative numbers (since multiplying two negative numbers yields a positive product).

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of integers and the integers themselves.
2. **Finding Candidates**: We need to identify:
   - The two largest numbers in the list.
   - The two smallest numbers in the list.
3. **Calculating Products**: Compute the products of the two largest numbers and the two smallest numbers.
4. **Result**: The maximum of these two products will be our answer.

Given the constraints (up to 200,000 integers), we need an efficient solution. We can achieve this in a single pass through the list to find the required numbers.

Here's the complete Python program implementing this logic:

```python
def max_product_of_pairs():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    if n < 2:
        return  # Not enough numbers to form a pair
    
    # Initialize the two largest and two smallest
    max1 = max2 = -float('inf')
    min1 = min2 = float('inf')
    
    for num in arr:
        # Update the two largest
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num
        
        # Update the two smallest
        if num < min1:
            min2 = min1
            min1 = num
        elif num < min2:
            min2 = num
    
    # Calculate the maximum product
    max_product = max(max1 * max2, min1 * min2)
    
    print(max_product)

```

### Explanation of the Code:
- We read all input at once for efficiency, especially with large input sizes.
- We initialize `max1`, `max2` for the two largest numbers and `min1`, `min2` for the two smallest numbers.
- We iterate through the list of integers, updating our maximum and minimum values as we go.
- Finally, we calculate the maximum product from the two largest and two smallest numbers and print the result.

### Complexity:
- **Time Complexity**: O(n), where n is the number of integers, since we make a single pass through the list.
- **Space Complexity**: O(1), as we are using a fixed amount of extra space regardless of the input size. 

This solution efficiently handles the constraints and provides the correct maximum product of two distinct integers from the list.