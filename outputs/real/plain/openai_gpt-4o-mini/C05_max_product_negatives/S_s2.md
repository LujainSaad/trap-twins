Here's a complete Python program that solves the problem of finding the largest power of a duo of heroes based on their strengths. The program reads input from standard input, calculates the maximum product of strengths of any two different heroes, and prints the result.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    strengths = list(map(int, data[1:n+1]))
    
    # We need the two largest strengths to maximize the product
    if n < 2:
        print(0)
        return
    
    # Find the two largest strengths
    max1 = max(strengths)
    strengths.remove(max1)  # Remove the largest to find the second largest
    max2 = max(strengths)
    
    # The largest power is the product of the two largest strengths
    largest_power = max1 * max2
    print(largest_power)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of heroes `n`, and the subsequent elements are the strengths of the heroes.
2. **Finding Maximum Strengths**: It finds the two largest strengths in the list. The first maximum is found using `max()`, and then it removes that maximum from the list to find the second maximum.
3. **Calculating Power**: The power of the duo is calculated as the product of the two largest strengths.
4. **Output**: Finally, it prints the largest power.

### Complexity:
- The time complexity is O(n) due to the linear scans to find the two maximum values.
- The space complexity is O(1) if we ignore the input storage since we are only using a few extra variables. 

This approach is efficient and works well within the given constraints.