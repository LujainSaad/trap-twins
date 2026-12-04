To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the sequence from 1 to n. Given that both sequences are permutations of the same set of numbers, we can leverage a more efficient approach than the traditional dynamic programming solution for LCS, which would be too slow for large inputs (O(n^2)).

### Approach
1. **Problem Analysis**: The problem requires finding the longest sequence of elements that appear in both given sequences in the same relative order, without necessarily being contiguous. The key observation here is that since both sequences are permutations of the numbers 1 to n, each number appears exactly once in each sequence.
2. **Insight**: We can transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence. Specifically:
   - **Mapping Positions**: For each element in the first sequence, record its position (index).
   - **Transform Second Sequence**: Create a new sequence where each element in the second sequence is replaced by its recorded position from the first sequence.
   - **LIS Calculation**: The LCS problem now reduces to finding the LIS in this transformed sequence. This is because any common subsequence between the original sequences must appear in increasing order of their indices in the first sequence, and the transformed sequence captures this requirement.
3. **Algorithm Selection**: The LIS can be efficiently computed in O(n log n) time using a greedy algorithm with binary search. This involves maintaining a dynamic array where each element represents the smallest possible tail value for all increasing subsequences of a given length.

### Solution Code
```python
import bisect

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+n+n]))
    
    pos = [0] * (n + 1)
    for idx, num in enumerate(a):
        pos[num] = idx
        
    c = [pos[x] for x in b]
    
    tail = []
    for x in c:
        idx = bisect.bisect_left(tail, x)
        if idx == len(tail):
            tail.append(x)
        else:
            tail[idx] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, `n` and `m` (where `m` is equal to `n`), followed by two sequences `a` and `b`, each of length `n`.
2. **Position Mapping**: We create an array `pos` where `pos[num]` stores the index of `num` in the first sequence `a`. This helps in quickly looking up the position of any element from the second sequence in the first sequence.
3. **Transforming Sequence**: Using the `pos` array, we transform the second sequence `b` into a new sequence `c` where each element is replaced by its position in the first sequence `a`.
4. **Finding LIS**: We compute the length of the longest increasing subsequence (LIS) in the transformed sequence `c` using a dynamic approach with binary search:
   - **Dynamic Array `tail`**: This array keeps track of the smallest possible tail values for increasing subsequences of various lengths encountered so far.
   - **Binary Search**: For each element in `c`, we use binary search to find the position in `tail` where the element can replace an existing element or be appended to extend the subsequence.
5. **Output Result**: The length of the `tail` array at the end of processing all elements in `c` gives the length of the LCS, which is printed as the result.

This approach efficiently reduces the LCS problem to an LIS problem, leveraging the properties of permutations to achieve an optimal O(n log n) solution.