To solve this problem, we need to find the length of the longest common subsequence (LCS) between two sequences that are permutations of the same set of numbers. The key insight here is leveraging the properties of permutations to transform the LCS problem into a longest increasing subsequence (LIS) problem, which can be efficiently solved in O(n log n) time.

### Approach
1. **Problem Analysis**: The problem requires finding the longest sequence that appears in both given sequences in the same order, without necessarily being contiguous. Given that both sequences are permutations of the numbers from 1 to n, we can exploit this property to simplify the problem.
2. **Key Insight**: For sequences that are permutations of each other, the LCS problem can be reduced to finding the LIS in a transformed sequence. Specifically, we map each element in the second sequence to its position in the first sequence. The LIS of this transformed sequence corresponds to the LCS of the original sequences.
3. **Algorithm Selection**: The LIS problem is efficiently solved using a greedy algorithm with binary search. This algorithm maintains a list where each element represents the smallest possible tail value for an increasing subsequence of a given length. By processing each element and updating this list using binary search, we achieve an O(n log n) solution.
4. **Complexity Analysis**: The algorithm involves:
   - **O(n)** time to map elements from the second sequence to their positions in the first sequence.
   - **O(n log n)** time to compute the LIS using binary search for each element in the transformed sequence.
   Thus, the overall complexity is O(n log n), which is optimal for the given constraints (n ≤ 10^5).

### Solution Code
```python
import bisect

def main():
    n = int(input().split()[0])
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    
    pos = [0] * (n + 1)
    for idx, num in enumerate(A):
        pos[num] = idx
        
    c = [pos[x] for x in B]
    
    tail = []
    for x in c:
        if not tail or x > tail[-1]:
            tail.append(x)
        else:
            idx = bisect.bisect_left(tail, x)
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers `n` and `m` (where `m = n`), followed by two sequences `A` and `B`, each a permutation of numbers from 1 to `n`.
2. **Position Mapping**: We create an array `pos` where `pos[num]` stores the index of `num` in sequence `A`.
3. **Transformed Sequence**: Using `pos`, we transform sequence `B` into a new sequence `c` where each element is the position of the corresponding element from `B` in sequence `A`.
4. **Finding LIS**: We compute the length of the longest increasing subsequence (LIS) in `c` using a greedy approach with binary search. The algorithm maintains a list `tail` where each element is the smallest tail value for an increasing subsequence of a specific length. For each element in `c`, if it is larger than the last element in `tail`, it is appended. Otherwise, we find the position where the element can replace an existing element in `tail` to maintain the smallest possible tail values.
5. **Output Result**: The length of `tail` at the end of processing gives the length of the LCS, which is printed as the result.

This approach efficiently reduces the LCS problem to an LIS problem, leveraging the properties of permutations and the optimal solution for LIS to handle large input sizes within feasible time complexity.