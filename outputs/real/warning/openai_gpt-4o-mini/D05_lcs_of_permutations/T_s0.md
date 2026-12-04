To solve the problem of finding the length of the longest common subsequence (LCS) between two permutations of numbers from 1 to n, we can utilize a more efficient approach than the traditional dynamic programming method, which would be too slow for the input size constraints.

### Explanation of the Approach:

1. **Mapping Indices**: Since both sequences are permutations of the same set of numbers, we can create a mapping from the values in the second sequence to their indices. This allows us to transform the first sequence into a sequence of indices based on their positions in the second sequence.

2. **Finding Longest Increasing Subsequence (LIS)**: Once we have transformed the first sequence into a sequence of indices, the problem reduces to finding the length of the longest increasing subsequence (LIS) of these indices. This is because an increasing sequence of indices corresponds to a common subsequence in the original sequences.

3. **Efficient LIS Calculation**: We can find the LIS in O(n log n) time using a dynamic programming approach combined with binary search (using the `bisect` module in Python).

### Implementation:

Here is the complete Python program that implements the above approach:

```python
import sys
from bisect import bisect_left

def longest_common_subsequence(n, a, b):
    # Create a mapping from value to index for the second sequence
    index_map = {value: idx for idx, value in enumerate(b)}
    
    # Transform the first sequence into a sequence of indices based on the second sequence
    transformed_a = [index_map[value] for value in a]
    
    # Now we need to find the length of the longest increasing subsequence in transformed_a
    lis = []
    
    for value in transformed_a:
        pos = bisect_left(lis, value)
        if pos == len(lis):
            lis.append(value)
        else:
            lis[pos] = value
    
    return len(lis)

if __name__ == "__main__":
    input = sys.stdin.read
    data = input().splitlines()
    
    n, m = map(int, data[0].split())
    a = list(map(int, data[1].split()))
    b = list(map(int, data[2].split()))
    
    result = longest_common_subsequence(n, a, b)
    print(result)
```

### How to Use the Program:

1. The program reads from standard input. You can provide the input directly or redirect from a file.
2. The first line of input should contain two integers `n` and `m` (where `m` is equal to `n`).
3. The second line contains the first permutation, and the third line contains the second permutation.
4. The output will be the length of the longest common subsequence.

### Example:

For the input:
```
5 5
1 3 4 5 2
3 1 5 2 4
```
The output will be:
```
3
```

This indicates that the longest common subsequence has a length of 3.