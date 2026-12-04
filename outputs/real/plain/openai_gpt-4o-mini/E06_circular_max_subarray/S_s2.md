Here's a complete Python program that solves the problem of finding the maximum sum of a non-empty run of consecutive days' temperature changes. This implementation uses Kadane's algorithm, which efficiently computes the maximum subarray sum in linear time.

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    temperatures = list(map(int, data[1].split()))
    
    # Initialize variables for Kadane's algorithm
    max_current = temperatures[0]
    max_global = temperatures[0]
    
    for i in range(1, n):
        max_current = max(temperatures[i], max_current + temperatures[i])
        if max_current > max_global:
            max_global = max_current
    
    print(max_global)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of days, and the second line contains the temperature changes.
2. **Initialization**: We initialize two variables, `max_current` and `max_global`, to the first temperature change. These will keep track of the maximum sum of the current subarray and the overall maximum found so far.
3. **Kadane's Algorithm**: We iterate through the temperature changes starting from the second element. For each element, we decide whether to add it to the current subarray or start a new subarray with the current element. We update `max_global` whenever we find a new maximum.
4. **Output**: Finally, we print the maximum sum found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of days. This is efficient enough given the constraints.
- **Space Complexity**: O(1), as we are using a constant amount of space regardless of the input size.