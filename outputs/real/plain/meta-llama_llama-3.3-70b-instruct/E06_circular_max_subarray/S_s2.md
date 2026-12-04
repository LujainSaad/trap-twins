```python
def max_subarray_sum(arr):
    """
    Find the maximum sum of a subarray within the given array.

    Args:
    arr (list): A list of integers.

    Returns:
    int: The maximum sum of a subarray.
    """
    max_sum = float('-inf')  # Initialize max_sum to negative infinity
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum


def main():
    # Read the number of days
    n = int(input())

    # Read the temperature changes
    temperature_changes = list(map(int, input().split()))

    # Find the maximum total change
    max_total_change = max_subarray_sum(temperature_changes)

    # Print the result
    print(max_total_change)


if __name__ == "__main__":
    main()
```