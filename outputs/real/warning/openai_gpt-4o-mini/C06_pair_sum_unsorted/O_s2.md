To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `a[i] + a[j] = K`, we can utilize the fact that the input array is sorted in non-decreasing order. This allows us to use a two-pointer technique, which is efficient and suitable for this problem.

Here's a step-by-step breakdown of the approach:

1. **Initialization**: Start with two pointers, one at the beginning (`left`) and one at the end (`right`) of the array.

2. **Iterate with Two Pointers**:
   - Calculate the sum of the elements at the two pointers.
   - If the sum is equal to `K`, count this pair and move both pointers inward to find other potential pairs.
   - If the sum is less than `K`, move the `left` pointer to the right to increase the sum.
   - If the sum is greater than `K`, move the `right` pointer to the left to decrease the sum.

3. **Count Unique Pairs**: When a valid pair is found, we need to ensure that we count all combinations of the same values if they are repeated.

4. **Output the Count**: After processing all possible pairs, print the total count.

Here's the complete Python program implementing this logic:

```python
def count_pairs_with_sum(n, K, arr):
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == K:
            # Count how many times arr[left] and arr[right] occur
            if arr[left] == arr[right]:
                # All elements between left and right are the same
                count += (right - left) * (right - left + 1) // 2
                break
            else:
                # Count occurrences of arr[left]
                left_count = 1
                while left + 1 < right and arr[left] == arr[left + 1]:
                    left_count += 1
                    left += 1
                
                # Count occurrences of arr[right]
                right_count = 1
                while right - 1 > left and arr[right] == arr[right - 1]:
                    right_count += 1
                    right -= 1
                
                count += left_count * right_count
                left += 1
                right -= 1
        elif current_sum < K:
            left += 1
        else:
            right -= 1
    
    return count

# Read input
import sys
input = sys.stdin.read
data = input().split()

n = int(data[0])
K = int(data[1])
arr = list(map(int, data[2:n+2]))

# Get the result
result = count_pairs_with_sum(n, K, arr)

# Print the result
print(result)
```

### Explanation of the Code:
- The function `count_pairs_with_sum` takes the number of elements `n`, the target sum `K`, and the sorted array `arr`.
- We use two pointers to traverse the array and count valid pairs.
- The counting of occurrences is handled when a valid pair is found, ensuring that we account for duplicates correctly.
- Finally, the result is printed after reading the input.

This approach runs in O(n) time complexity, which is efficient given the constraints.