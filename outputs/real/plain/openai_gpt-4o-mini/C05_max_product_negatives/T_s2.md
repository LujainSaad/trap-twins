Here's a complete Python 3 program that solves the problem of finding the maximum product of two integers from a list. The program reads input from standard input, processes the data to find the maximum product, and then outputs the result.

```python
def max_product_of_two(n, numbers):
    # We need to find the two largest and two smallest numbers
    if n < 2:
        return 0  # Not enough numbers to form a product

    # Initialize the two largest and two smallest numbers
    max1 = max2 = -float('inf')
    min1 = min2 = float('inf')

    for number in numbers:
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

    # The maximum product can be either from the two largest or the two smallest (in case of negative numbers)
    return max(max1 * max2, min1 * min2)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    numbers = list(map(int, data[1].split()))
    
    result = max_product_of_two(n, numbers)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of integers `n`, and the second line contains the integers themselves.
  
2. **Finding Maximum and Minimum**: The program iterates through the list of numbers to find:
   - The two largest numbers (`max1` and `max2`).
   - The two smallest numbers (`min1` and `min2`).

3. **Calculating the Maximum Product**: The maximum product is computed as the maximum of the product of the two largest numbers and the product of the two smallest numbers (to account for cases where both numbers are negative).

4. **Output**: Finally, the result is printed.

This approach is efficient with a time complexity of O(n), which is suitable given the constraints (up to 200,000 integers).