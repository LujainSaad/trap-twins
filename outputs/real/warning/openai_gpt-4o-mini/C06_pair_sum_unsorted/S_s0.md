To solve the problem of counting the number of pairs of weights that sum up to a given value \( K \), we can utilize a two-pointer technique. This approach is efficient and works well given the constraints of the problem.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the number of weights \( n \) and the target sum \( K \), followed by the list of weights which is guaranteed to be in non-decreasing order.

2. **Two-Pointer Technique**: 
   - We will initialize two pointers: one starting at the beginning of the list (`left`) and the other at the end of the list (`right`).
   - We will check the sum of the weights at these two pointers:
     - If the sum is equal to \( K \), we have found a valid pair. We will then move both pointers inward to look for other pairs.
     - If the sum is less than \( K \), we need a larger sum, so we move the `left` pointer to the right.
     - If the sum is greater than \( K \), we need a smaller sum, so we move the `right` pointer to the left.
   - We will continue this process until the two pointers meet.

3. **Counting Unique Pairs**: Since the weights are distinct, we can simply count each valid pair we find.

Here is the complete Python program implementing this logic:

```python
def count_pairs_with_sum(n, K, weights):
    left = 0
    right = n - 1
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

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    weights = list(map(int, data[2:n+2]))
    
    result = count_pairs_with_sum(n, K, weights)
    print(result)
```

### Explanation of the Code:
- The function `count_pairs_with_sum` takes the number of weights, the target sum \( K \), and the list of weights as input.
- It initializes two pointers and a counter for valid pairs.
- The while loop continues until the `left` pointer is less than the `right` pointer, checking the sum of the weights at these pointers and adjusting the pointers accordingly.
- Finally, the result is printed.

### Complexity:
- **Time Complexity**: \( O(n) \) because each pointer only traverses the list once.
- **Space Complexity**: \( O(1) \) since we are using a constant amount of extra space.

This solution is efficient and works well within the provided constraints.