```python
import sys

def max_xor_subarray(arr):
    """
    Find the maximum possible bitwise XOR of a non-empty contiguous subarray.
    
    Parameters:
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
    # Read the input from standard input
    n = int(sys.stdin.readline())
    arr = list(map(int, sys.stdin.readline().split()))
    
    # Find and print the maximum XOR of a non-empty contiguous subarray
    max_xor = max_xor_subarray(arr)
    sys.stdout.write(str(max_xor) + '\n')

if __name__ == "__main__":
    main()
```