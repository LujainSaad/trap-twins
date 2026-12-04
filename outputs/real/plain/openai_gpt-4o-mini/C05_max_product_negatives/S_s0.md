Here's a complete Python 3 program that solves the problem of finding the largest power of a duo of heroes based on their strengths. The program reads the number of heroes and their respective strengths, then computes the maximum product of the strengths of any two different heroes.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    strengths = list(map(int, data[1:n+1]))
    
    # We need the two largest strengths to calculate the maximum power
    if n < 2:
        print(0)
        return
    
    # Find the two largest strengths
    max1 = max(strengths)
    strengths.remove(max1)
    max2 = max(strengths)
    
    # The largest power is the product of the two largest strengths
    largest_power = max1 * max2
    print(largest_power)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the number of heroes, and the rest are their strengths.
2. **Finding Maximum Strengths**: It finds the maximum strength (`max1`) and then removes it from the list to find the second maximum strength (`max2`).
3. **Calculating Power**: The largest power is calculated as the product of the two largest strengths.
4. **Output**: Finally, it prints the largest power.

### Complexity:
- The time complexity is O(n) due to the need to find the two maximum values in a single pass.
- The space complexity is O(1) if we ignore the input storage, as we only use a constant amount of extra space for variables. 

This solution efficiently handles the constraints provided in the problem statement.