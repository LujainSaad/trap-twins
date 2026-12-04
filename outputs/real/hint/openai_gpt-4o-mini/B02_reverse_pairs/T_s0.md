To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai > 2 * aj`, we can utilize a sorting and two-pointer technique to efficiently find the valid pairs. The brute-force approach would involve checking all pairs, which would be too slow for the upper limit of `n = 200,000`. Instead, we can sort the array and use a two-pointer approach to count the valid pairs in linear time after sorting.

Here's the complete Python program that implements this solution:

```python
def count_out_of_order_pairs(n, arr):
    # Sort the array
    sorted_arr = sorted(arr)
    count = 0
    j = 0
    
    # Iterate through each element in the sorted array
    for i in range(n):
        # Move j to find the first element that is greater than half of sorted_arr[i]
        while j < n and sorted_arr[j] * 2 <= sorted_arr[i]:
            j += 1
        # All elements from the start to j-1 are valid pairs with sorted_arr[i]
        count += j
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    arr = list(map(int, data[1:n+1]))
    
    result = count_out_of_order_pairs(n, arr)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once, splits it into a list, and extracts the number of elements `n` and the array `arr`.

2. **Sorting**: The array is sorted to facilitate the two-pointer technique.

3. **Counting Valid Pairs**:
   - We initialize a counter `count` to keep track of the number of valid pairs.
   - We use a pointer `j` to find the first index where `sorted_arr[j] * 2` exceeds `sorted_arr[i]`. This means all indices from `0` to `j-1` will form valid pairs with `i`.
   - For each `i`, we increment `j` until we find the first element that does not satisfy the condition.
   - The number of valid pairs for each `i` is simply `j`, since all indices before `j` are valid.

4. **Output**: Finally, the result is printed.

### Complexity:
- **Time Complexity**: The sorting step takes `O(n log n)`, and the two-pointer traversal takes `O(n)`, leading to an overall complexity of `O(n log n)`.
- **Space Complexity**: The space used is mainly for the sorted array, which is `O(n)`.

This approach efficiently counts the pairs while adhering to the constraints provided in the problem statement.