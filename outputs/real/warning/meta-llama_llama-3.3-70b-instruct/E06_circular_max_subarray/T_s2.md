```python
def max_subarray_sum(arr):
    """
    Find the maximum sum of a subarray within the given array.
    """
    max_sum = float('-inf')
    current_sum = 0

    for num in arr:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)

    return max_sum


def max_circular_subarray_sum(arr):
    """
    Find the maximum sum of a subarray that can wrap around the given array.
    """
    total_sum = sum(arr)
    max_ending_here = max_ending_here = arr[0]
    max_so_far = arr[0]
    min_ending_here = min_ending_here = arr[0]
    min_so_far = arr[0]

    for num in arr[1:]:
        max_ending_here = max(num, max_ending_here + num)
        max_so_far = max(max_so_far, max_ending_here)
        min_ending_here = min(num, min_ending_here + num)
        min_so_far = min(min_so_far, min_ending_here)

    if total_sum == min_so_far:
        return max_so_far
    else:
        return max(max_so_far, total_sum - min_so_far)


def main():
    n = int(input())
    arr = list(map(int, input().split()))

    max_sum = max_circular_subarray_sum(arr)
    print(max_sum)


if __name__ == "__main__":
    main()
```