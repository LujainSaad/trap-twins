To solve the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K, we can take advantage of the fact that the input array is sorted in non-decreasing order. This allows us to use a two-pointer technique to efficiently find the pairs.

Here's a step-by-step breakdown of the approach:

1. **Initialize Two Pointers**: Start one pointer at the beginning of the array (`left`) and the other pointer at the end of the array (`right`).

2. **Iterate with Conditions**:
   - Calculate the sum of the elements at the two pointers.
   - If the sum is equal to K, count this pair and move both pointers inward to look for new pairs.
   - If the sum is less than K, move the `left` pointer to the right to increase the sum.
   - If the sum is greater than K, move the `right` pointer to the left to decrease the sum.

3. **Count Unique Pairs**: When a valid pair is found, we need to ensure that we count all possible pairs that can be formed with the same values (if duplicates exist).

4. **Output the Count**: After processing all possible pairs, print the total count.

Here is the complete Python program implementing this logic:

```python
def count_pairs_with_sum(n, K, arr):
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == K:
            # Count duplicates for arr[left]
            left_value = arr[left]
            right_value = arr[right]
            if left_value == right_value:
                # All elements between left and right are the same
                count += (right - left) * (right - left + 1) // 2
                break
            else:
                # Count duplicates for arr[left]
                left_count = 1
                while left + 1 < right and arr[left] == arr[left + 1]:
                    left_count += 1
                    left += 1
                
                # Count duplicates for arr[right]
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
- It uses two pointers to find pairs that sum to `K` and counts how many such pairs exist, taking care of duplicates.
- The input is read from standard input, which is suitable for competitive programming environments.
- Finally, the result is printed.

This solution is efficient with a time complexity of O(n), making it suitable for the input size constraints provided.