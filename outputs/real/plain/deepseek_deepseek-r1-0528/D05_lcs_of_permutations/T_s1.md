To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the numbers from 1 to n. The key insight here is that since both sequences are permutations of the same set of numbers, we can transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence, which can be efficiently computed in O(n log n) time.

### Approach
1. **Problem Transformation**: 
   - Given two sequences, A and B, both permutations of 1 to n, we first create a position array `pos` where `pos[x]` stores the index of element `x` in sequence A.
   - We then construct a new sequence `C` where each element `C[i]` is the position of `B[i]` in sequence A. This transformation converts the problem of finding the LCS of A and B into finding the LIS of sequence `C`.

2. **Finding the Longest Increasing Subsequence (LIS)**:
   - The LIS of sequence `C` will give the length of the LCS of sequences A and B. This is because any increasing subsequence in `C` corresponds to a sequence of elements in B that appear in increasing order in A, which is the definition of a common subsequence.
   - To compute the LIS efficiently, we use a greedy algorithm with binary search. We maintain a dynamic array `tail` where `tail[i]` is the smallest possible tail value for all increasing subsequences of length `i+1`. For each element in `C`, we use binary search to find the position where the element can replace or extend the current `tail` array.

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
1. **Reading Input**: The input consists of two integers `n` and `m` (where `m` is always equal to `n`), followed by two sequences A and B, each of length `n`.
2. **Position Mapping**: We create an array `pos` where `pos[x]` holds the index of element `x` in sequence A. This helps in quickly locating the positions of elements from B in A.
3. **Sequence Transformation**: Using the `pos` array, we transform sequence B into sequence `C`, where each element in `C` is the position of the corresponding element from B in sequence A.
4. **LIS Calculation**: We compute the length of the longest increasing subsequence (LIS) of sequence `C` using a dynamic approach with binary search. The `tail` array keeps track of the smallest tail values for increasing subsequences of various lengths. For each element in `C`, we determine where it fits in the `tail` array to either extend the longest subsequence or optimize future extensions.
5. **Output Result**: The length of the `tail` array at the end of processing all elements in `C` gives the length of the LCS, which is printed as the result.

This approach efficiently reduces the LCS problem to an LIS problem, leveraging the properties of permutations and the efficiency of binary search to achieve an optimal solution.