Here's a complete Python program that solves the problem of finding the maximum product of two distinct integers from a list. The program reads the input, processes the data to find the two largest integers, and then calculates and prints their product.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    numbers = list(map(int, data[1:n+1]))
    
    # We need to find the two largest numbers
    if n < 2:
        return  # Invalid case based on the problem constraints
    
    # Initialize the two largest numbers
    max1 = max2 = 0
    
    for number in numbers:
        if number > max1:
            max2 = max1
            max1 = number
        elif number > max2:
            max2 = number
    
    # The maximum product of the two largest numbers
    max_product = max1 * max2
    print(max_product)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of integers, and the subsequent elements are the integers themselves.
2. **Finding the Two Largest Numbers**: We initialize two variables, `max1` and `max2`, to keep track of the largest and second-largest numbers. We iterate through the list of numbers, updating these variables as we find larger values.
3. **Calculating the Product**: Once we have the two largest numbers, we calculate their product and print it.

### Complexity:
- **Time Complexity**: O(n), where n is the number of integers. We only make a single pass through the list.
- **Space Complexity**: O(1), since we only use a fixed amount of additional space regardless of the input size. 

This solution efficiently handles the constraints provided in the problem statement.