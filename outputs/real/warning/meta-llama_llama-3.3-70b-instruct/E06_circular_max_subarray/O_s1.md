```python
def max_subarray_sum(n, arr):
    """
    This function calculates the maximum sum of a subarray within the given array.
    
    Parameters:
    n (int): The number of elements in the array.
    arr (list): The input array.
    
    Returns:
    int: The maximum sum of a subarray.
    """
    max_sum = float('-inf')  # Initialize max_sum as negative infinity
    current_sum = 0  # Initialize current_sum as 0
    
    for num in arr:
        current_sum = max(num, current_sum + num)  # Update current_sum
        max_sum = max(max_sum, current_sum)  # Update max_sum
    
    return max_sum

# Read input from standard input
n = int(input())
arr = list(map(int, input().split()))

# Calculate and print the maximum sum
max_sum = max_subarray_sum(n, arr)
print(max_sum)
```

This Python program uses Kadane's algorithm to find the maximum sum of a subarray within the given array. It iterates through the array, maintaining a running sum (`current_sum`) and updating the maximum sum (`max_sum`) whenever it finds a larger sum. The algorithm has a time complexity of O(n), where n is the number of elements in the array.