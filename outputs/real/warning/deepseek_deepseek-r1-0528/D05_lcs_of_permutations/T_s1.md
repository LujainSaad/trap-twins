To solve this problem, we need to find the length of the longest common subsequence (LCS) between two sequences that are permutations of the numbers from 1 to n. The key insight here is leveraging the fact that both sequences are permutations of the same set, allowing us to transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence.

### Approach
1. **Problem Transformation**: 
   - Since both sequences are permutations of 1 to n, each element in the second sequence can be mapped to its position in the first sequence. This mapping creates a new sequence where each element represents the index of the corresponding element in the first sequence.
   
2. **Longest Increasing Subsequence (LIS)**:
   - The problem of finding the LCS between the two sequences reduces to finding the LIS in the transformed sequence. This is because any common subsequence between the original sequences must appear in increasing order of their indices in the first sequence, which corresponds to an increasing subsequence in the transformed sequence.

3. **Efficient LIS Calculation**:
   - The LIS can be efficiently computed in O(n log n) time using a dynamic programming approach combined with binary search. We maintain a list where each element represents the smallest possible tail value for all increasing subsequences of a given length. For each element in the transformed sequence, we use binary search to find the position where the element can be placed to maintain the increasing order, either by replacing an existing element or appending to the list.

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+m]))
    
    pos = [0] * (n + 1)
    for idx, num in enumerate(a):
        pos[num] = idx
        
    c = [pos[x] for x in b]
    
    dp = []
    for x in c:
        i = bisect.bisect_left(dp, x)
        if i == len(dp):
            dp.append(x)
        else:
            dp[i] = x
            
    print(len(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, n and m (where m is equal to n), followed by two sequences, `a` and `b`, each of length n.
2. **Position Mapping**: We create an array `pos` where `pos[num]` stores the index of `num` in the sequence `a`.
3. **Sequence Transformation**: Using the `pos` array, we transform the sequence `b` into a new sequence `c` where each element is the position of the corresponding element from `b` in `a`.
4. **Finding LIS**: We compute the length of the longest increasing subsequence (LIS) in `c` using a dynamic programming approach:
   - Initialize an empty list `dp`.
   - For each element `x` in `c`, find the leftmost position in `dp` where `x` can be inserted to maintain a sorted order using binary search.
   - If the position is at the end of `dp`, append `x`; otherwise, replace the element at that position with `x`.
5. **Output Result**: The length of `dp` at the end of processing all elements in `c` gives the length of the LCS, which is printed as the result.

This approach efficiently transforms the LCS problem into an LIS problem, leveraging the properties of permutations and binary search to achieve optimal performance. The algorithm runs in O(n log n) time, making it suitable for large inputs up to 10^5 elements.