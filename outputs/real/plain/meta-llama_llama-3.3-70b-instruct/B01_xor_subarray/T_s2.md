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
    # Read input from standard input
    n = int(sys.stdin.readline().strip())
    arr = list(map(int, sys.stdin.readline().strip().split()))

    # Find the maximum XOR of a non-empty contiguous subarray
    max_xor = max_xor_subarray(arr)

    # Write output to standard output
    sys.stdout.write(str(max_xor) + '\n')

if __name__ == "__main__":
    main()
```