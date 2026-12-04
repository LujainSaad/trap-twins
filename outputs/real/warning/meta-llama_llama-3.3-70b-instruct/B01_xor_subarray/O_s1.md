```python
def max_subarray_sum(n, arr):
    """
    Find the maximum possible sum of a non-empty contiguous subarray.

    Args:
    n (int): The number of elements in the array.
    arr (list): The array of integers.

    Returns:
    int: The maximum sum of a non-empty contiguous subarray.
    """
    # Initialize the maximum sum and the current sum to the first element of the array
    max_sum = current_sum = arr[0]

    # Iterate over the array starting from the second element
    for num in arr[1:]:
        # Update the current sum to be the maximum of the current number and the sum of the current number and the previous current sum
        current_sum = max(num, current_sum + num)
        
        # Update the maximum sum to be the maximum of the current maximum sum and the current sum
        max_sum = max(max_sum, current_sum)

    return max_sum


def main():
    # Read the number of elements in the array
    n = int(input())

    # Read the array of integers
    arr = list(map(int, input().split()))

    # Find and print the maximum sum of a non-empty contiguous subarray
    print(max_subarray_sum(n, arr))


if __name__ == "__main__":
    main()
```