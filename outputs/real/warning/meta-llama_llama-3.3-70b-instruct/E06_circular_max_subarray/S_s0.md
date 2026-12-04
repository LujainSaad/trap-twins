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
    current_sum = 0  # Initialize current_sum as 0

    for num in arr:
        current_sum = max(num, current_sum + num)  # Update current_sum
        max_sum = max(max_sum, current_sum)  # Update max_sum

    return max_sum


def main():
    """
    Read the input, find the maximum sum of a subarray, and print the result.
    """
    n = int(input())  # Read the number of days
    arr = list(map(int, input().split()))  # Read the temperature changes

    max_sum = max_subarray_sum(arr)  # Find the maximum sum of a subarray
    print(max_sum)  # Print the result


if __name__ == "__main__":
    main()
```