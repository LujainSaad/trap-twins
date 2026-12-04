Here is a complete Python program that solves the problem of counting the number of pairs of weights that sum up to a specified value \( K \). The program reads input from standard input, processes the weights, and outputs the count of valid pairs.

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
1. **Function `count_pairs_with_sum(weights, K)`**:
   - This function uses a two-pointer technique to find pairs of weights that sum to \( K \).
   - It initializes two pointers: `left` starting at the beginning of the list and `right` at the end.
   - It iterates while `left` is less than `right`:
     - If the sum of the weights at the two pointers equals \( K \), it increments the count and moves both pointers inward.
     - If the sum is less than \( K \), it moves the `left` pointer to the right to increase the sum.
     - If the sum is greater than \( K \), it moves the `right` pointer to the left to decrease the sum.

2. **Function `main()`**:
   - Reads input from standard input.
   - Parses the number of weights \( n \) and the target sum \( K \).
   - Reads the weights into a list.
   - Calls the `count_pairs_with_sum` function and prints the result.

### Complexity:
- The time complexity of this solution is \( O(n) \) since each weight is processed at most twice (once by each pointer).
- The space complexity is \( O(1) \) for the pointers and count, as we are not using any additional data structures that scale with input size. 

This program efficiently counts the pairs of weights that sum to \( K \) even for large input sizes, adhering to the constraints provided.