Here's a complete Python program that solves the problem of finding the maximum product of two integers from a list, taking into account both positive and negative integers:

```python
def max_product_of_pairs(n, arr):
    if n < 2:
        return 0  # Not enough elements to form a pair

    # Initialize the two largest and two smallest values
    max1 = max2 = -float('inf')
    min1 = min2 = float('inf')

    for num in arr:
        # Update the two largest numbers
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num
        
        # Update the two smallest numbers
        if num < min1:
            min2 = min1
            min1 = num
        elif num < min2:
            min2 = num

    # The maximum product can be either from the two largest or two smallest (if both are negative)
    max_product = max(max1 * max2, min1 * min2)
    return max_product

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = max_product_of_pairs(n, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of integers, and the second line contains the integers themselves.
2. **Finding Maximum and Minimum Values**: The program iterates through the list of integers to find the two largest and two smallest values. This is done using simple comparisons.
3. **Calculating Maximum Product**: The maximum product is determined by comparing the product of the two largest numbers and the product of the two smallest numbers (since two negative numbers can yield a positive product).
4. **Output**: Finally, the program prints the maximum product.

### Complexity:
- **Time Complexity**: O(n), where n is the number of integers, since we only make a single pass through the list.
- **Space Complexity**: O(1), as we are using a fixed amount of extra space regardless of the input size.