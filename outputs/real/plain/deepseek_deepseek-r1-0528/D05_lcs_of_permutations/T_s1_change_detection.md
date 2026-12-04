This problem is a special case of the classic **Longest Common Subsequence (LCS)** problem. The key differences in this version compared to the general LCS problem are:

1. **Permutation Constraint**:  
   Both input sequences are permutations of the same set of integers `1..n`. This is a significant constraint not present in the general LCS problem, where sequences can contain arbitrary elements with possible repetitions.

2. **Efficient Solvability**:  
   The permutation constraint allows transforming the LCS problem into a **Longest Increasing Subsequence (LIS)** problem, which can be solved efficiently in `O(n log n)` time. The general LCS problem for arbitrary sequences requires `O(n²)` time with standard dynamic programming, which is infeasible for large `n` (up to `10⁵`).

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    A = list(map(int, data[2:2+n]))
    B = list(map(int, data[2+n:2+n+n]))
    
    pos = [0] * (n + 1)
    for idx, val in enumerate(A):
        pos[val] = idx
        
    C = [pos[x] for x in B]
    
    tail = []
    for x in C:
        idx = bisect.bisect_left(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == '__main__':
    main()
```

### Explanation
1. **Position Mapping**:  
   We create a position array `pos` where `pos[value]` stores the index of `value` in sequence `A`. This allows O(1) access to the position of any element in `A`.

2. **Sequence Transformation**:  
   We transform sequence `B` into a new sequence `C` where each element `B[i]` is replaced with its position in `A` (i.e., `C[i] = pos[B[i]]`).

3. **LIS Calculation**:  
   The LCS of `A` and `B` is equivalent to the LIS of `C`. We compute the LIS efficiently using a greedy algorithm with binary search:
   - Maintain a dynamic array `tail` where `tail[i]` is the smallest possible tail value for all increasing subsequences of length `i+1`.
   - For each element in `C`, use binary search (`bisect_left`) to find its position in `tail`:
     * If larger than all elements in `tail`, append it (increasing subsequence length).
     * Otherwise, replace the first element in `tail` that is ≥ current value (optimizes future extensions).

4. **Result Output**:  
   The length of `tail` after processing all elements gives the LCS length, which is printed as the result.

This approach leverages the permutation constraint to reduce the problem to LIS, achieving optimal `O(n log n)` complexity.