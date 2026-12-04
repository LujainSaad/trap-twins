```python
def max_subarray_sum(arr):
    max_sum = float('-inf')
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum

def max_circular_subarray_sum(arr):
    max_kadane = max_subarray_sum(arr)
    total_sum = sum(arr)
    min_kadane = max_subarray_sum([-x for x in arr])

    if total_sum == min_kadane:
        return max_kadane
    else:
        return max(max_kadane, total_sum + min_kadane)

n = int(input())
arr = list(map(int, input().split()))

max_sum = max_circular_subarray_sum(arr)
print(max_sum)
```