To solve this problem, we need to find the length of the longest common subsequence (LCS) between two sequences that are permutations of the numbers from 1 to n. Given the constraints where n can be as large as 10^5, a standard dynamic programming approach for LCS (which runs in O(n^2)) is infeasible. Instead, we leverage the fact that both sequences are permutations, allowing us to transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence, which can be solved efficiently in O(n log n) time.

### Approach
1. **Problem Transformation**: 
   - Since both sequences are permutations of 1 to n, each element in the second sequence (B) can be mapped to its position in the first sequence (A). This creates a new sequence (C) where each element C[i] represents the position of B[i] in A.
   
2. **Key Insight**: 
   - The problem of finding the LCS between A and B translates to finding the longest increasing subsequence (LIS) in the transformed sequence C. This is because any common subsequence between A and B must appear in increasing order of their positions in A, and the sequence C captures these positions in the order they appear in B.

3. **Efficient LIS Calculation**:
   - The LIS of sequence C is computed using a greedy algorithm with binary search. We maintain a dynamic array `tail` where `tail[i]` stores the smallest possible tail value for all increasing subsequences of length `i+1`. For each element in C, we use binary search to find the appropriate position in `tail` to either extend an existing subsequence or replace an element to potentially allow longer subsequences in the future.

### Solution Code
```python
import sys
import bisect

def main():
    data = sys.stdin.readline().split()
    n = int(data[0])
    A = list(map(int, sys.stdin.readline().split()))
    B = list(map(int, sys.stdin.readline().split()))
    
    pos = [0] * (n + 1)
    for idx, num in enumerate(A):
        pos[num] = idx
        
    C = [pos[x] for x in B]
    
    tail = []
    for x in C:
        i = bisect.bisect_left(tail, x)
        if i == len(tail):
            tail.append(x)
        else:
            tail[i] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers `n` and `m` (where `m = n`), followed by two sequences `A` and `B`, each of length `n`.
2. **Position Mapping**: We create an array `pos` where `pos[num]` stores the index of `num` in sequence `A`. This helps in quickly mapping each element of `B` to its position in `A`.
3. **Sequence Transformation**: Using the `pos` array, we transform sequence `B` into sequence `C`, where each element `C[i]` is the position of `B[i]` in `A`.
4. **LIS Calculation**: We compute the length of the longest increasing subsequence (LIS) in `C` using a dynamic array `tail`. For each element `x` in `C`, we use binary search to find the leftmost position in `tail` where `x` can be inserted to maintain a sorted order. If `x` is larger than all elements in `tail`, it extends the subsequence; otherwise, it replaces the first element in `tail` that is greater than or equal to `x`, ensuring future elements can form longer subsequences.
5. **Output Result**: The length of `tail` at the end of processing all elements in `C` gives the length of the LCS, which is printed as the result.

This approach efficiently reduces the LCS problem to an LIS problem, leveraging the properties of permutations and binary search to achieve an optimal O(n log n) solution.