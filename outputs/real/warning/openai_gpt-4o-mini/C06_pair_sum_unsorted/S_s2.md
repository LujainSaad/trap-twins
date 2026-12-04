To solve the problem of counting the number of pairs of weights that sum up to a given value \( K \), we can utilize a two-pointer technique. This approach is efficient and works well given the constraints of the problem.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of weights \( n \) and the target sum \( K \), followed by the list of weights.
2. **Two-Pointer Technique**: 
   - Initialize two pointers: one at the start of the list (`left`) and one at the end of the list (`right`).
   - Calculate the sum of the weights at these two pointers.
   - If the sum is equal to \( K \), we have found a valid pair. We then move both pointers inward to look for other potential pairs.
   - If the sum is less than \( K \), we need a larger sum, so we move the `left` pointer to the right.
   - If the sum is greater than \( K \), we need a smaller sum, so we move the `right` pointer to the left.
3. **Count Unique Pairs**: Ensure that we only count pairs of different weights, which is inherently handled by the two-pointer method since we only move the pointers inward.

Here is the complete Python program implementing the above logic:

```python
def count_pairs_with_sum(weights, K):
    left = 0
    right = len(weights) - 1
    count = 0
    
    while left < right:
        current_sum = weights[left] + weights[right]
        
        if current_sum == K:
            count += 1
            left += 1
            right -= 1
        elif current_sum < K:
            left += 1
        else:
            right -= 1
            
    return count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    weights = list(map(int, data[1].split()))
    
    result = count_pairs_with_sum(weights, K)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The function `count_pairs_with_sum` implements the two-pointer technique to count pairs that sum to \( K \).
- The `main` function handles input reading and invokes the counting function, then prints the result.
- The program is designed to handle the maximum constraints efficiently, operating in \( O(n) \) time complexity due to the linear traversal of the weights list.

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
This indicates that there are two pairs of weights (1, 6) and (2, 5) that sum to 7.