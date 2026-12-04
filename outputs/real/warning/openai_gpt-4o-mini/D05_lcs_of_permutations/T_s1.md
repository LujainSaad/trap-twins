To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers from 1 to n, we can utilize a more efficient approach than the traditional dynamic programming method. Given the constraints where n can be as large as 100,000, we need to ensure our solution runs in linear time.

### Approach:

1. **Mapping Indices**: Since both sequences are permutations of the same set of numbers, we can create a mapping of the indices of the elements in the second sequence. This allows us to transform the first sequence into a sequence of indices based on their positions in the second sequence.

2. **Finding Longest Increasing Subsequence (LIS)**: The problem of finding the LCS can be reduced to finding the longest increasing subsequence (LIS) of the transformed sequence of indices. This is because the order of elements must be preserved, and the increasing sequence of indices will correspond to the common elements in the same order.

3. **Efficient LIS Calculation**: We can use a binary search approach to efficiently compute the LIS in O(n log n) time.

### Implementation:

Here's the complete Python program that implements the above approach:

```python
import sys
import bisect

def longest_common_subsequence(n, a, b):
    # Create a mapping from value to its index in array b
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Transform array a to the indices in array b
    transformed_a = [index_map[value] for value in a]
    
    # Find the length of the longest increasing subsequence in transformed_a
    lis = []
    
    for value in transformed_a:
        pos = bisect.bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
            
    return len(lis)

# Read input
input = sys.stdin.read
data = input().splitlines()
n, m = map(int, data[0].split())
a = list(map(int, data[1].split()))
b = list(map(int, data[2].split()))

# Calculate and print the result
result = longest_common_subsequence(n, a, b)
print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the sizes of the sequences, and the subsequent lines contain the sequences themselves.

2. **Index Mapping**: We create a dictionary `index_map` that maps each element in sequence `b` to its index. This allows us to quickly find where each element of `a` appears in `b`.

3. **Transforming Sequence**: We create `transformed_a`, which contains the indices of elements of `a` as they appear in `b`.

4. **Finding LIS**: We maintain a list `lis` where we use binary search (via `bisect`) to efficiently find the position to replace or append elements, thereby maintaining the increasing order.

5. **Output**: Finally, we print the length of the longest increasing subsequence, which corresponds to the length of the longest common subsequence.

This solution is efficient and works well within the given constraints.