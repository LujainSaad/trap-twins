Here's a complete Python program that solves the problem of finding the largest power of a duo of heroes based on their strengths. The program reads the number of heroes and their respective strengths, then calculates the maximum product of any two different strengths.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    strengths = list(map(int, data[1:n+1]))
    
    # To find the two largest strengths
    if n < 2:
        print(0)
        return
    
    # Initialize the two largest values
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

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of heroes, and the subsequent elements are their strengths.
2. **Finding the Two Largest Strengths**: We iterate through the list of strengths to find the two largest values (`max1` and `max2`). This is done in a single pass, ensuring the solution is efficient.
3. **Calculating the Largest Power**: The largest power of a duo is simply the product of the two largest strengths found.
4. **Output**: Finally, the program prints the largest power.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 heroes).
- The space complexity is O(1) since we only use a fixed amount of extra space regardless of the input size.