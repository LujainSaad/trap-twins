```python
def max_subarray_sum(arr):
    """
    Find the maximum sum of a subarray within the given array.
    
    Args:
    arr (list): A list of integers representing the temperature changes.
    
    Returns:
    int: The maximum sum of a subarray.
    """
    max_sum = float('-inf')  # Initialize max_sum as negative infinity
    current_sum = 0
    
    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    
    return max_sum

def main():
    # Read the number of days
    n = int(input())
    
    # Read the temperature changes
    arr = list(map(int, input().split()))
    
    # Find and print the maximum total change
    max_total = max_subarray_sum(arr)
    print(max_total)

if __name__ == "__main__":
    main()
```

This Python program uses Kadane's algorithm to find the maximum sum of a subarray within the given array of temperature changes. The `max_subarray_sum` function iterates through the array, maintaining a running sum of the current subarray and updating the maximum sum as needed. The `main` function reads the input, calls `max_subarray_sum`, and prints the result.