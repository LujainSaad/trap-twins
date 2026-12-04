Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program reads input from standard input and outputs the result to standard output.

```python
def count_pairs_with_sum(n, K, arr):
    count = 0
    left = 0
    right = n - 1
    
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
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    arr = list(map(int, data[1].split()))
    
    result = count_pairs_with_sum(n, K, arr)
    print(result)
```

### Explanation of the Code:

1. **Function Definition**: The function `count_pairs_with_sum` takes three parameters: the number of integers `n`, the target sum `K`, and the list of integers `arr`.

2. **Two-Pointer Technique**: 
   - We initialize two pointers: `left` starting at the beginning of the array and `right` starting at the end.
   - We loop while `left` is less than `right`.
   - We calculate the `current_sum` of the elements at the `left` and `right` indices.
   - If `current_sum` equals `K`, we found a valid pair, so we increment the count and move both pointers inward.
   - If `current_sum` is less than `K`, we move the `left` pointer to the right to increase the sum.
   - If `current_sum` is greater than `K`, we move the `right` pointer to the left to decrease the sum.

3. **Input Handling**: The program reads all input at once, splits it into lines, and processes the first line to get `n` and `K`, and the second line to get the list of integers.

4. **Output**: Finally, it prints the count of valid pairs.

### Complexity:
- The time complexity of this solution is O(n) since each element is processed at most twice (once by each pointer).
- The space complexity is O(1) as we are using a constant amount of extra space. 

This approach is efficient and works well within the given constraints.