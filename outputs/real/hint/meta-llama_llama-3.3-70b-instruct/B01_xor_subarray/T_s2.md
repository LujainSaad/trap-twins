```python
import sys

def max_xor_subarray(arr):
    """
    Find the maximum possible bitwise XOR of a non-empty contiguous subarray.

    Args:
    arr (list): A list of non-negative integers.

    Returns:
    int: The maximum XOR of a non-empty contiguous subarray.
    """
    n = len(arr)
    max_xor = 0

    # Iterate over all possible subarrays
    for i in range(n):
        xor = 0
        for j in range(i, n):
            # Calculate the XOR of the current subarray
            xor ^= arr[j]
            # Update the maximum XOR
            max_xor = max(max_xor, xor)

    return max_xor

def main():
    # Read the number of elements
    n = int(sys.stdin.readline().strip())
    # Read the array
    arr = list(map(int, sys.stdin.readline().strip().split()))
    # Find the maximum XOR of a non-empty contiguous subarray
    max_xor = max_xor_subarray(arr)
    # Print the result
    print(max_xor)

if __name__ == "__main__":
    main()
```