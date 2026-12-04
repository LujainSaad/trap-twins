To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of the numbers from 1 to n, we can utilize a more efficient approach than the traditional dynamic programming solution. Given that both sequences are permutations of the same set of numbers, we can map the elements of one sequence to their indices in the other sequence and then find the longest increasing subsequence (LIS) of these indices.

Here's a complete Python program that implements this approach:

```python
def longest_common_subsequence(n, a, b):
    # Create a mapping from value to index for the second sequence
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Create a list of indices for the first sequence based on the second sequence
    transformed_a = [index_map[value] for value in a]
    
    # Now we need to find the length of the longest increasing subsequence in transformed_a
    from bisect import bisect_left
    
    lis = []
    
    for value in transformed_a:
        pos = bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
            
    return len(lis)

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    result = longest_common_subsequence(n, a, b)
    print(result)
```

### Explanation of the Code:

1. **Input Reading**: The program reads the input directly from standard input, which is suitable for competitive programming environments.

2. **Mapping Indices**: We create a dictionary `index_map` that maps each value in the second sequence `b` to its index. This allows us to quickly find the position of each element of `a` in `b`.

3. **Transforming Sequence**: We transform the first sequence `a` into a list of indices based on their positions in `b`. This transformed list represents the positions of elements of `a` in the order they appear in `b`.

4. **Finding LIS**: We use a binary search approach (via `bisect_left`) to efficiently find the length of the longest increasing subsequence in the transformed list. This is done in O(n log n) time complexity.

5. **Output**: Finally, we print the length of the longest common subsequence.

### Complexity:
- Time Complexity: O(n log n) due to the LIS calculation.
- Space Complexity: O(n) for storing the index mapping and the transformed list.

This solution is efficient and works well within the given constraints.