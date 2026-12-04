To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers, we can leverage the fact that both sequences are permutations of the same set of numbers. This allows us to transform the problem into one of finding the longest increasing subsequence (LIS) of indices.

Here's the step-by-step breakdown of the solution:

1. **Mapping Values to Indices**: Since both sequences are permutations of the same numbers, we can create a mapping from the values in the second sequence to their indices. This allows us to transform the first sequence into a sequence of indices based on their positions in the second sequence.

2. **Finding the Longest Increasing Subsequence**: Once we have the transformed sequence of indices, the problem reduces to finding the longest increasing subsequence (LIS) of these indices. This can be efficiently solved using a dynamic programming approach with binary search, achieving a time complexity of O(n log n).

3. **Implementation**: We will read the input, perform the mapping, and then compute the LIS using a list to maintain the smallest ending values of increasing subsequences of various lengths.

Here is the complete Python program implementing the above logic:

```python
def longest_common_subsequence(n, a, b):
    # Step 1: Create a mapping from value to index for sequence b
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Step 2: Transform sequence a into indices based on sequence b
    transformed_a = [index_map[value] for value in a]
    
    # Step 3: Find the length of the longest increasing subsequence in transformed_a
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
- **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the sizes of the sequences, and the next two lines contain the sequences themselves.
- **Mapping**: We create a dictionary `index_map` that maps each value in sequence `b` to its index.
- **Transformation**: We create `transformed_a`, which contains the indices of elements of `a` as they appear in `b`.
- **LIS Calculation**: We use a list `lis` to store the smallest ending values of increasing subsequences. We use `bisect_left` from the `bisect` module to efficiently find the position to replace or append in `lis`.
- **Output**: Finally, we print the length of the longest increasing subsequence, which corresponds to the length of the longest common subsequence of the original sequences.

This approach is efficient and works well within the given constraints.