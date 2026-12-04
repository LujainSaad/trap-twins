To solve the problem of finding the largest power of a duo of heroes based on their strengths, we need to determine the maximum product of the strengths of any two distinct heroes. Given the constraints, we can achieve this efficiently.

### Approach:
1. **Input Reading**: We will read the number of heroes and their respective strengths.
2. **Finding the Two Largest Strengths**: Since the product of two numbers is maximized when both numbers are the largest, we only need to find the two largest strengths among the heroes.
3. **Calculate the Product**: The largest power will be the product of these two largest strengths.

### Steps:
- Read the input values.
- Identify the two largest strengths using a simple linear scan.
- Compute the product of these two strengths and print the result.

This approach is efficient with a time complexity of O(n), which is suitable given the constraints (up to 200,000 heroes).

Here is the complete Python program implementing this logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])  # number of heroes
    strengths = list(map(int, data[1:n+1]))  # strengths of the heroes
    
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
- We read all input at once for efficiency, especially with larger inputs.
- We parse the number of heroes and their strengths.
- We maintain two variables, `max1` and `max2`, to track the largest and second-largest strengths as we iterate through the list.
- Finally, we compute the product of `max1` and `max2` and print the result.

### Complexity:
- **Time Complexity**: O(n) - We traverse the list of strengths once.
- **Space Complexity**: O(1) - We only use a fixed amount of extra space for the two maximum values. 

This solution is efficient and works well within the provided constraints.