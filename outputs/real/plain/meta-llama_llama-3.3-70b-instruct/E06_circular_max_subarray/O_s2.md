```python
import sys

def max_subarray_sum(n, arr):
    """
    Find the maximum sum of a subarray within the given array.

    Args:
    n (int): The number of elements in the array.
    arr (list): The array of integers.

    Returns:
    int: The maximum sum of a subarray.
    """
    max_sum = float('-inf')  # Initialize max_sum as negative infinity
    current_sum = 0  # Initialize current_sum as 0

    for num in arr:
        current_sum = max(num, current_sum + num)  # Update current_sum
        max_sum = max(max_sum, current_sum)  # Update max_sum

    return max_sum

def main():
    n = int(sys.stdin.readline().strip())  # Read the number of elements
    arr = list(map(int, sys.stdin.readline().strip().split()))  # Read the array

    max_sum = max_subarray_sum(n, arr)  # Find the maximum sum
    print(max_sum)  # Print the result

if __name__ == "__main__":
    main()
```