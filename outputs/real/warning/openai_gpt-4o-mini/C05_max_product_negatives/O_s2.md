To solve the problem of finding the maximum product of two distinct integers from a list, we can follow a straightforward approach. The key steps are:

1. **Input Reading**: Read the number of integers and the integers themselves.
2. **Finding the Two Largest Numbers**: Since the maximum product will be formed by the two largest distinct integers, we need to identify these two numbers.
3. **Calculating the Product**: Once we have the two largest numbers, we can compute their product.
4. **Output the Result**: Finally, print the computed product.

Given the constraints (with `n` up to 200,000 and integer values up to 1 billion), our solution should be efficient. A linear scan to find the two largest numbers will suffice, resulting in an O(n) time complexity.

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    numbers = list(map(int, data[1:n+1]))
    
    # Initialize the two largest numbers
    max1 = max2 = -1
    
    for number in numbers:
        if number > max1:
            max2 = max1
            max1 = number
        elif number > max2:
            max2 = number
    
    # Calculate the maximum product
    max_product = max1 * max2
    
    # Output the result
    print(max_product)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially with large inputs.
- We initialize `max1` and `max2` to keep track of the two largest numbers found during the iteration.
- As we iterate through the list of numbers:
  - If the current number is greater than `max1`, we update `max2` to be `max1` and then set `max1` to the current number.
  - If the current number is not greater than `max1` but is greater than `max2`, we update `max2`.
- After finding the two largest numbers, we compute their product and print it.

This approach ensures that we efficiently find the maximum product with minimal overhead, adhering to the problem's constraints.