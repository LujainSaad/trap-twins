To solve the problem of finding the maximum product of two distinct integers from a list, we can follow a straightforward approach. The key insight is that the maximum product will always be formed by the two largest numbers in the list.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the number of integers and the integers themselves.
2. **Finding the Two Largest Numbers**: We can efficiently find the two largest numbers in a single pass through the list.
3. **Calculating the Product**: Once we have the two largest numbers, we simply multiply them to get the desired result.
4. **Output the Result**: Finally, we print the product.

Given the constraints (with `n` up to 200,000), our approach will run in O(n) time, which is efficient enough.

Here is the complete Python program implementing this logic:

```python
def max_product_of_two(n, numbers):
    if n < 2:
        return 0  # Not enough numbers to form a product

    # Initialize the two largest numbers
    max1 = max2 = 0

    for num in numbers:
        if num > max1:
            max2 = max1  # Update second largest
            max1 = num    # Update largest
        elif num > max2:
            max2 = num    # Update second largest if current number is less than max1 but greater than max2

    return max1 * max2

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    numbers = list(map(int, data[1:n+1]))
    
    result = max_product_of_two(n, numbers)
    print(result)
```

### Explanation of the Code:
- We define a function `max_product_of_two` that takes the number of integers and the list of integers as input.
- We initialize two variables, `max1` and `max2`, to keep track of the largest and second-largest numbers.
- We iterate through each number in the list:
  - If the current number is greater than `max1`, we update `max2` to be `max1` and then set `max1` to the current number.
  - If the current number is not greater than `max1` but is greater than `max2`, we update `max2`.
- Finally, we return the product of `max1` and `max2`.
- In the main block, we read the input, parse it, and call our function to get the result, which we then print.

This solution is efficient and handles the constraints provided in the problem statement effectively.