To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the sequence from 1 to n. The key insight here is leveraging the fact that both sequences are permutations of the same set of numbers, allowing us to transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence.

### Approach
1. **Problem Transformation**: 
   - Given two sequences, `a` and `b`, both permutations of 1 to n, we first create a position array `pos` where `pos[x]` stores the index of element `x` in sequence `a`.
   - Using this position array, we transform sequence `b` into a new sequence `c` where each element `b[i]` is replaced by its corresponding position in sequence `a`, i.e., `c[i] = pos[b[i]]`.

2. **Finding Longest Increasing Subsequence (LIS)**:
   - The problem now reduces to finding the length of the longest increasing subsequence in sequence `c`. This is because any common subsequence between `a` and `b` corresponds to an increasing subsequence in `c` (since the indices in `a` must appear in increasing order to maintain the relative order in both sequences).

3. **Efficient LIS Calculation**:
   - We use an efficient algorithm to compute the length of the LIS in O(n log n) time. This involves maintaining a dynamic array `tail` where `tail[i]` represents the smallest tail value of all increasing subsequences of length `i+1`.
   - For each element in `c`, we use binary search (via `bisect_left`) to find the position in `tail` where the element can be placed to maintain the increasing order. If the element is larger than all elements in `tail`, it extends the current longest subsequence. Otherwise, it replaces the first element in `tail` that is larger than or equal to it, ensuring future elements can form longer subsequences.

### Solution Code
```python
import sys
import bisect

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    pos = [0] * (n + 1)
    for idx, num in enumerate(a):
        pos[num] = idx
        
    c = [pos[x] for x in b]
    
    tail = []
    for x in c:
        i = bisect.bisect_left(tail, x)
        if i == len(tail):
            tail.append(x)
        else:
            tail[i] = x
            
    print(len(tail))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` and `m` (which is equal to `n`), followed by the sequences `a` and `b`.
2. **Position Mapping**: The `pos` array maps each number in sequence `a` to its index. For example, if `a` is `[1, 3, 4, 5, 2]`, then `pos[1] = 0`, `pos[3] = 1`, etc.
3. **Transforming Sequence `b`**: Sequence `b` is transformed into sequence `c` by replacing each element with its corresponding index from sequence `a`. For instance, if `b` is `[3, 1, 5, 2, 4]`, then `c` becomes `[pos[3], pos[1], ...] = [1, 0, 3, 4, 2]`.
4. **Computing LIS**: The algorithm processes each element in `c`:
   - If the element is larger than the last element in `tail`, it is appended to `tail`, extending the current longest subsequence.
   - Otherwise, it replaces the first element in `tail` that is greater than or equal to it, ensuring `tail` remains sorted and future elements can potentially form longer subsequences.
5. **Output Result**: The length of `tail` at the end of processing gives the length of the longest common subsequence, which is printed as the result.

This approach efficiently transforms the LCS problem into an LIS problem, leveraging the properties of permutations and binary search to achieve optimal performance.