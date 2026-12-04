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
    max_xor = 0
    for i in range(len(arr)):
        xor = 0
        for j in range(i, len(arr)):
            xor ^= arr[j]
            max_xor = max(max_xor, xor)
    return max_xor

def main():
    # Read the number of elements in the array
    n = int(sys.stdin.readline().strip())

    # Read the array elements
    arr = list(map(int, sys.stdin.readline().strip().split()))

    # Find and print the maximum XOR of a non-empty contiguous subarray
    print(max_xor_subarray(arr))

if __name__ == "__main__":
    main()
```