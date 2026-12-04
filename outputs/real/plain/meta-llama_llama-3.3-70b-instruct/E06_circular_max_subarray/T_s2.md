```python
def max_subarray_sum(arr):
    max_sum = float('-inf')
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

def max_circular_subarray_sum(arr):
    total_sum = sum(arr)
    max_kadane = max_subarray_sum(arr)

    # Find the maximum sum of a subarray that wraps around
    max_wrap = total_sum + min_subarray_sum(arr)

    # Return the maximum of the two sums
    return max(max_kadane, max_wrap)

def min_subarray_sum(arr):
    min_sum = float('inf')
    current_sum = 0

    for num in arr:
        current_sum = min(num, current_sum + num)
        min_sum = min(min_sum, current_sum)

    return min_sum

n = int(input())
arr = list(map(int, input().split()))

if all(x <= 0 for x in arr):
    print(max(arr))
else:
    print(max_circular_subarray_sum(arr))
```