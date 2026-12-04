
To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the numbers from 1 to n. The key insight here is leveraging the properties of permutations to transform the LCS problem into a longest increasing subsequence (LIS) problem, which can be efficiently solved in O(n log n) time.

### Approach
1. **Problem Transformation**: Since both sequences are permutations of the same set of numbers (1 to n), we can map the positions of elements in the first sequence. This allows us to convert the second sequence into an array of positions relative to the first sequence. 
2. **Longest Increasing Subsequence (LIS)**: The problem of finding the LCS between the two sequences now reduces to finding the LIS in the transformed array. This is because any common subsequence must appear in increasing order in the transformed array (as the indices from the first sequence must be in ascending order to maintain the subsequence property).
3. **Efficient LIS Calculation**: We use a dynamic programming approach combined with binary search to compute the LIS efficiently. We maintain an array `tail` where `tail[i]` represents the smallest possible tail value for an increasing subsequence of length `i+1`. For each element in the transformed array, we use binary search to find the appropriate position in `tail` to either extend the subsequence or replace an existing element to potentially allow longer subsequences in the future.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+2*n]))
    
    pos = [0] * (n+1)
    for i in range(n):
        pos[a[i]] = i
        
    c = [pos[x] for x in b]
    
    tail = []
    for x in c:
        low, high = 0, len(tail)
        while low < high:
            mid = (low + high) // 2
            if tail[mid] < x:
                low = mid + 1
            else:
                high = mid
        if low == len(tail):
            tail.append(x)
        else:
            tail[low] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers `n` and `m` (where `m` is equal to `n`), followed by two sequences `a` and `b`, each a permutation of numbers from 1 to `n`.
2. **Position Mapping**: We create a position array `pos` where `pos[x]` stores the index of element `x` in the first sequence `a`.
3. **Transforming Sequence `b`**: Using the `pos` array, we transform the second sequence `b` into an array `c` where each element is the position of the corresponding element from `b` in the sequence `a`.
4. **Computing LIS**: We compute the length of the longest increasing subsequence (LIS) in the transformed array `c` using a dynamic approach with binary search. The `tail` array keeps track of the smallest tail values for increasing subsequences of various lengths. For each element in `c`, we determine where it fits in the `tail` array:
   - If the element is larger than all elements in `tail`, it extends the longest subsequence.
   - Otherwise, it replaces the first element in `tail` that is greater than or equal to it, allowing potential longer subsequences in subsequent steps.
5. **Output Result**: The length of the `tail` array at the end of processing gives the length of the LCS, which is printed as the result.

This approach efficiently transforms the LCS problem into an LIS problem, leveraging the properties of permutations and binary search to achieve optimal performance.