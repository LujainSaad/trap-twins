To solve the problem of counting the number of pairs of weights that sum up to a given value \( K \), we can utilize a two-pointer technique. This approach is efficient and well-suited for the sorted nature of the input weights.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We'll read the number of weights \( n \) and the target sum \( K \), followed by the list of weights.
2. **Two-Pointer Technique**: 
   - Initialize two pointers: one at the start of the list (`left`) and one at the end (`right`).
   - Calculate the sum of the weights at these two pointers.
   - If the sum is equal to \( K \), we count this pair and move both pointers inward to find other potential pairs.
   - If the sum is less than \( K \), we move the `left` pointer to the right to increase the sum.
   - If the sum is greater than \( K \), we move the `right` pointer to the left to decrease the sum.
3. **Count Unique Pairs**: Ensure that we only count pairs of different weights.

This approach runs in \( O(n) \) time complexity, which is efficient given the constraints.

Here's the complete Python program implementing the above logic:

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
- The `count_pairs_with_sum` function implements the two-pointer technique to count pairs that sum to \( K \).
- The `main` function handles input reading and invokes the counting function, then prints the result.
- The program is designed to read from standard input, making it suitable for competitive programming environments.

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