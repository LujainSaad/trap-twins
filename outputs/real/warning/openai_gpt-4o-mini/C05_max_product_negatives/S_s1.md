To solve the problem of finding the largest power of a duo of heroes based on their strengths, we need to compute the maximum product of the strengths of any two different heroes. Given the constraints, we can efficiently determine this by focusing on the two highest strengths in the list.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of heroes and their respective strengths.
2. **Finding Maximum Strengths**: We need to identify the two largest strengths from the list. This can be done in a single pass through the list.
3. **Calculating the Maximum Power**: The maximum power of a duo will be the product of these two largest strengths.
4. **Output the Result**: Finally, we will print the result.

The algorithm runs in O(n) time complexity, which is efficient given the constraints (up to 200,000 heroes).

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    strengths = list(map(int, data[1:n+1]))
    
    if n < 2:
        print(0)
        return
    
    # Initialize the two largest strengths
    max1 = max2 = 0
    
    for strength in strengths:
        if strength > max1:
            max2 = max1
            max1 = strength
        elif strength > max2:
            max2 = strength
    
    # The largest power is the product of the two largest strengths
    largest_power = max1 * max2
    print(largest_power)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially with large inputs.
- We parse the number of heroes and their strengths.
- We initialize two variables, `max1` and `max2`, to keep track of the two largest strengths.
- We iterate through the list of strengths:
  - If the current strength is greater than `max1`, we update `max2` to be `max1` and then set `max1` to the current strength.
  - If the current strength is not greater than `max1` but is greater than `max2`, we update `max2`.
- Finally, we compute the product of `max1` and `max2` and print the result.

This solution is efficient and handles the maximum constraints comfortably.