Here's a complete Python program that solves the problem of counting non-empty contiguous subarrays whose sum is at most K. The program uses a two-pointer technique to efficiently count the valid subarrays.

```python
def count_subarrays_with_sum_at_most_k(n, K, arr):
    left = 0
    current_sum = 0
    count = 0
    
    for right in range(n):
        current_sum += arr[right]
        
        while current_sum > K and left <= right:
            current_sum -= arr[left]
            left += 1
        
        # All subarrays ending at 'right' and starting from 'left' to 'right' are valid
        count += (right - left + 1)
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:n+2]))
    
    result = count_subarrays_with_sum_at_most_k(n, K, arr)
    print(result)
```

### Explanation:
1. **Input Reading**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (the number of elements) and `K` (the maximum allowed sum). The rest are the elements of the array.
  
2. **Two-Pointer Technique**: 
   - We maintain two pointers, `left` and `right`. The `right` pointer expands the window by adding elements to `current_sum`.
   - If `current_sum` exceeds `K`, we increment the `left` pointer to reduce the sum until it is less than or equal to `K`.
   - For each position of `right`, the number of valid subarrays that end at `right` is `(right - left + 1)`, which is added to the count.

3. **Output**: Finally, the program prints the total count of valid subarrays.

This approach runs in O(n) time complexity, making it efficient enough for the input limits provided.