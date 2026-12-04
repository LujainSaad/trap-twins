Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that i < j and ai > 2 * aj. The program uses a combination of sorting and a two-pointer technique to efficiently count the valid pairs.

```python
def count_out_of_order_pairs(n, arr):
    # Sort the array while keeping track of the original indices
    sorted_arr = sorted((value, index) for index, value in enumerate(arr))
    
    count = 0
    j = 0  # Pointer for the second element in the pair
    
    # Iterate through the sorted array
    for i in range(n):
        # Move j to the right while the condition is satisfied
        while j < n and sorted_arr[i][0] > 2 * sorted_arr[j][0]:
            j += 1
        # Count the valid pairs
        count += j - i - 1  # j is one past the valid index
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    arr = list(map(int, data[1].split()))
    
    result = count_out_of_order_pairs(n, arr)
    print(result)
```

### Explanation:
1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of elements `n`, and the second line contains the array of integers.

2. **Sorting**: The array is sorted while keeping track of the original indices. This is done to facilitate the two-pointer technique.

3. **Two-Pointer Technique**: 
   - We iterate through each element in the sorted array using index `i`.
   - For each `i`, we move the pointer `j` to find how many elements to the right of `i` satisfy the condition `sorted_arr[i][0] > 2 * sorted_arr[j][0]`.
   - The number of valid pairs for each `i` is `j - i - 1`, since `j` is one past the last valid index.

4. **Output**: Finally, the program prints the total count of valid pairs.

### Complexity:
- The sorting step takes O(n log n).
- The two-pointer traversal takes O(n).
- Thus, the overall time complexity is O(n log n), which is efficient for the input limits provided.