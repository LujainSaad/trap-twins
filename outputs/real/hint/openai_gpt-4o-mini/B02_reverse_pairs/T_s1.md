Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai > 2 * aj`. The program uses a combination of sorting and a two-pointer technique to efficiently count the valid pairs.

```python
def count_out_of_order_pairs(n, arr):
    # Sort the array while keeping track of original indices
    sorted_arr = sorted((value, index) for index, value in enumerate(arr))
    
    count = 0
    j = 0
    
    # Iterate through the sorted array
    for i in range(n):
        # Move j to find the first element that is more than half of sorted_arr[i][0]
        while j < n and sorted_arr[j][0] * 2 <= sorted_arr[i][0]:
            j += 1
        # All elements from j to n-1 are valid pairs with i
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

1. **Input Handling**: The program reads all input at once and splits it into a list. The first element is the size of the array `n`, and the rest are the elements of the array.

2. **Sorting**: The array is sorted while keeping track of the original indices. This helps in efficiently finding pairs later.

3. **Two-Pointer Technique**: 
   - We initialize a pointer `j` that will help us find the first index where the condition `sorted_arr[j][0] * 2 <= sorted_arr[i][0]` fails.
   - For each element at index `i`, we increment `j` until we find an element that does not satisfy the condition. All indices from `j` to `n-1` will form valid pairs with `i`.

4. **Counting Valid Pairs**: For each `i`, the number of valid pairs is simply the count of indices from `j` to `n-1`, which is `j` itself since `j` is the count of valid elements.

5. **Output**: Finally, the result is printed.

This approach is efficient with a time complexity of `O(n log n)` due to sorting, followed by a linear scan, making it suitable for the input limits provided.