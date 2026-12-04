```python
import sys

def max_subarray_sum(arr):
    max_sum = float('-inf')
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

def max_circular_subarray_sum(arr):
    max_kadane = max_subarray_sum(arr)

    # Calculate the total sum of the array
    total_sum = sum(arr)

    # Calculate the maximum sum of a subarray that wraps around
    max_wrap = total_sum + max_subarray_sum([-x for x in arr])

    # Return the maximum of the two
    return max(max_kadane, max_wrap)

def main():
    n = int(input())
    arr = list(map(int, input().split()))

    # Calculate the maximum sum of a subarray that does not wrap around
    max_kadane = max_subarray_sum(arr)

    # Calculate the maximum sum of a subarray that wraps around
    max_wrap = max_circular_subarray_sum(arr)

    # Print the maximum sum
    print(max(max_kadane, max_wrap))

if __name__ == "__main__":
    main()
```