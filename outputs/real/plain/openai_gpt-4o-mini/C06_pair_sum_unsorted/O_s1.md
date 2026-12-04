Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program reads input from standard input and outputs the result to standard output.

```python
def count_pairs_with_sum(n, K, arr):
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum < K:
            left += 1
        elif current_sum > K:
            right -= 1
        else:
            # When we find a valid pair
            count += 1
            
            # Move both pointers to find new pairs
            left += 1
            right -= 1
            
            # Skip duplicates for left
            while left < right and arr[left] == arr[left - 1]:
                left += 1
            
            # Skip duplicates for right
            while left < right and arr[right] == arr[right + 1]:
                right -= 1
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    arr = list(map(int, data[1].split()))
    
    result = count_pairs_with_sum(n, K, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of integers) and `K` (the target sum). The second line contains the integers in non-decreasing order.

2. **Two-Pointer Technique**: 
   - We initialize two pointers: `left` starting at the beginning of the array and `right` at the end.
   - We calculate the sum of the elements at these two pointers.
   - If the sum is less than `K`, we move the `left` pointer to the right to increase the sum.
   - If the sum is greater than `K`, we move the `right` pointer to the left to decrease the sum.
   - If the sum equals `K`, we have found a valid pair. We increment the count and move both pointers inward, while also skipping any duplicate values to avoid counting the same pair multiple times.

3. **Output**: Finally, the program prints the count of valid pairs.

This solution is efficient with a time complexity of O(n), making it suitable for the input constraints provided.