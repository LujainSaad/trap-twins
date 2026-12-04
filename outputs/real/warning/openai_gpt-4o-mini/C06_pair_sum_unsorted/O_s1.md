To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai + aj = K`, we can utilize the two-pointer technique. Given that the array is sorted in non-decreasing order, this approach will be efficient and straightforward.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two pointers, one (`left`) at the beginning of the array and the other (`right`) at the end of the array.

2. **Iterate with Conditions**:
   - Calculate the sum of the elements at the two pointers.
   - If the sum is equal to `K`, count this pair and move both pointers inward to explore other potential pairs.
   - If the sum is less than `K`, move the `left` pointer to the right to increase the sum.
   - If the sum is greater than `K`, move the `right` pointer to the left to decrease the sum.

3. **Count Pairs**: Each time a valid pair is found, increment the count.

4. **Output the Result**: After processing all potential pairs, print the count.

This method is efficient with a time complexity of O(n), which is suitable given the constraints.

Here is the complete Python program implementing the above logic:

```python
def count_pairs_with_sum(n, K, arr):
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == K:
            count += 1
            left += 1
            right -= 1
        elif current_sum < K:
            left += 1
        else:
            right -= 1
            
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_pairs_with_sum(n, K, arr)
    print(result)
```

### Explanation of the Code:
- The function `count_pairs_with_sum` takes the number of elements `n`, the target sum `K`, and the sorted list `arr`.
- It initializes two pointers and counts valid pairs as described.
- The main block reads input, processes it, and prints the result.

### Example Usage:
For the input:
```
4 7
1 2 5 6
```
The output will be:
```
2
```
This indicates that there are two pairs `(1, 6)` and `(2, 5)` that sum to `7`.