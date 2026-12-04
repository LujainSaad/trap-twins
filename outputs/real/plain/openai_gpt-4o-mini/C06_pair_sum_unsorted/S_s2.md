Here's a complete Python program that solves the problem of counting the number of pairs of weights that sum up to a given value \( K \). The program reads input from standard input, processes the weights, and outputs the count of valid pairs.

```python
def count_pairs_with_sum(weights, K):
    left = 0
    right = len(weights) - 1
    count = 0
    
    while left < right:
        current_sum = weights[left] + weights[right]
        if current_sum < K:
            left += 1
        elif current_sum > K:
            right -= 1
        else:
            count += 1
            left += 1
            right -= 1
            
            # To avoid counting duplicates, move left and right to the next different weights
            while left < right and weights[left] == weights[left - 1]:
                left += 1
            while left < right and weights[right] == weights[right + 1]:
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
   - This function takes a list of weights and the target sum \( K \).
   - It uses a two-pointer technique to find pairs of weights that sum to \( K \).
   - The `left` pointer starts at the beginning of the list, and the `right` pointer starts at the end.
   - Depending on the sum of the weights at these pointers, it either moves the `left` pointer up (if the sum is less than \( K \)) or moves the `right` pointer down (if the sum is greater than \( K \)).
   - If a valid pair is found, it increments the count and moves both pointers to avoid counting the same weights again.

2. **Function `main()`**:
   - This function handles input and output.
   - It reads the input, splits it into the number of weights \( n \) and the target sum \( K \), and then reads the weights into a list.
   - It calls the `count_pairs_with_sum` function and prints the result.

### Input and Output:
- The program expects input in the specified format and will output the number of valid pairs directly to standard output. 

### Complexity:
- The time complexity of this solution is \( O(n) \), which is efficient given the constraints, as it processes each weight at most twice (once by each pointer).