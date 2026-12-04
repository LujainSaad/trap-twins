Here's a complete Python program that solves the problem of counting non-empty contiguous subarrays whose sum is at most K. The program uses a two-pointer technique to efficiently count the valid subarrays.

```python
def count_subarrays_with_sum_at_most_k(n, K, arr):
    left = 0
    current_sum = 0
    count = 0

    for right in range(n):
        current_sum += arr[right]

        while current_sum > K and left <= right:
            current_sum -= arr[left]
            left += 1

        # All subarrays ending at 'right' and starting from 'left' to 'right' are valid
        count += (right - left + 1)

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))

    result = count_subarrays_with_sum_at_most_k(n, K, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of elements) and `K` (the maximum sum allowed). The rest are the elements of the array.

2. **Counting Subarrays**:
   - We maintain a `left` pointer to track the start of the current subarray and a `current_sum` to keep track of the sum of the current subarray.
   - We iterate through the array with a `right` pointer. For each position of `right`, we add the current element to `current_sum`.
   - If `current_sum` exceeds `K`, we increment the `left` pointer to reduce the sum until it is less than or equal to `K`.
   - For each position of `right`, the number of valid subarrays that can be formed is `(right - left + 1)`, which counts all subarrays ending at `right` and starting from any index between `left` and `right`.

3. **Output**: Finally, the program prints the total count of valid subarrays.

This solution efficiently counts the subarrays in O(n) time complexity, making it suitable for the input constraints.