```python
def max_subarray_sum(arr):
    """Find the maximum sum of a subarray within the given array."""
    max_sum = float('-inf')
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum


def max_circular_subarray_sum(arr):
    """Find the maximum sum of a subarray that can wrap around the given array."""
    total_sum = sum(arr)
    max_sum = max_subarray_sum(arr)
    max_wrap_sum = total_sum + max_subarray_sum([-x for x in arr])

    return max(max_sum, max_wrap_sum)


def main():
    n = int(input())
    arr = list(map(int, input().split()))

    max_sum = max_circular_subarray_sum(arr)

    print(max_sum)


if __name__ == "__main__":
    main()
```