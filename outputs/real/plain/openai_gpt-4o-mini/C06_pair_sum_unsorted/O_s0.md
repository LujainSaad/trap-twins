Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai + aj = K`, given a list of integers in non-decreasing order.

```python
def count_pairs_with_sum(n, K, arr):
    left = 0
    right = n - 1
    count = 0
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == K:
            # Count how many duplicates we have for arr[left] and arr[right]
            if arr[left] == arr[right]:
                # If both elements are the same, we can choose any two from the count
                count += (right - left) * (right - left + 1) // 2
                break
            else:
                # Count duplicates of arr[left]
                left_count = 1
                while left + 1 < right and arr[left] == arr[left + 1]:
                    left_count += 1
                    left += 1
                
                # Count duplicates of arr[right]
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
1. **Input Handling**: The program reads the input directly from standard input, which is suitable for competitive programming.
2. **Two-Pointer Technique**: 
   - We use two pointers, `left` starting from the beginning of the array and `right` starting from the end.
   - We calculate the sum of the elements at these two pointers.
   - If the sum equals `K`, we count how many pairs can be formed with the same values at these pointers.
   - If the sum is less than `K`, we move the `left` pointer to the right to increase the sum.
   - If the sum is greater than `K`, we move the `right` pointer to the left to decrease the sum.
3. **Counting Duplicates**: If we find a valid pair, we check for duplicates to count all possible pairs formed by those duplicates.
4. **Output**: Finally, the program prints the total count of valid pairs.

This approach is efficient with a time complexity of O(n), making it suitable for the input limits provided.