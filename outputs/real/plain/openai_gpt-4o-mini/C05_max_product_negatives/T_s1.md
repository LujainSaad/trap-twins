Here's a complete Python program that solves the problem of finding the maximum product of two integers from a given list. The program reads from standard input and outputs the maximum product.

```python
def max_product_of_two(n, arr):
    # Initialize the two largest and two smallest values
    max1 = max2 = -float('inf')  # For the two largest numbers
    min1 = min2 = float('inf')    # For the two smallest numbers
    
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
    
    # The maximum product can be either from the two largest or two smallest (in case of negatives)
    return max(max1 * max2, min1 * min2)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = max_product_of_two(n, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of integers, and the rest are the integers themselves.
2. **Finding Maximum and Minimum Products**:
   - The program maintains two largest (`max1`, `max2`) and two smallest (`min1`, `min2`) values as it iterates through the list.
   - It updates these values based on comparisons with the current number.
3. **Calculating the Maximum Product**: The maximum product is determined by comparing the product of the two largest numbers and the product of the two smallest numbers (to account for negative numbers).
4. **Output**: Finally, it prints the maximum product.

This approach is efficient with a time complexity of O(n), which is suitable given the constraints.