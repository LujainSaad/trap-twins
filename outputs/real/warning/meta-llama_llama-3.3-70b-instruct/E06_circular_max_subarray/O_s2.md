```python
def max_subarray_sum(n, arr):
    """
    This function calculates the maximum sum of a subarray within the given array.

    Args:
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


def main():
    n = int(input())  # Read the number of elements
    arr = list(map(int, input().split()))  # Read the array

    max_sum = max_subarray_sum(n, arr)  # Calculate the maximum sum
    print(max_sum)  # Print the result


if __name__ == "__main__":
    main()
```

This Python program uses Kadane's algorithm to find the maximum sum of a subarray within the given array. The algorithm iterates through the array, maintaining a running sum of the current subarray. If the current number is greater than the sum of the current number and the previous running sum, it starts a new subarray. The maximum sum found during the iteration is returned as the result.