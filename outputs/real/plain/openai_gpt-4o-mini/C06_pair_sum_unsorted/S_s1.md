Here's a complete Python program that solves the problem of counting the number of pairs of weights that sum up to a given value \( K \). The program reads input from standard input, processes the weights, and outputs the count of valid pairs.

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
   - This function takes a list of weights and the target sum \( K \).
   - It uses a two-pointer technique:
     - One pointer (`left`) starts at the beginning of the list, and the other pointer (`right`) starts at the end.
     - It calculates the sum of the weights at these two pointers.
     - If the sum equals \( K \), it increments the count and moves both pointers inward.
     - If the sum is less than \( K \), it moves the left pointer to the right to increase the sum.
     - If the sum is greater than \( K \), it moves the right pointer to the left to decrease the sum.
   - The process continues until the two pointers meet.

2. **Function `main()`**:
   - Reads input from standard input.
   - Parses the first line to get \( n \) (number of weights) and \( K \) (target sum).
   - Parses the second line to get the list of weights.
   - Calls the `count_pairs_with_sum` function and prints the result.

### Input and Output:
- The program expects input in the specified format and outputs the number of valid pairs that sum to \( K \). 

### Complexity:
- The time complexity of this solution is \( O(n) \), which is efficient given the constraints \( 1 \leq n \leq 200,000 \). The space complexity is \( O(1) \) since we are using a constant amount of extra space.