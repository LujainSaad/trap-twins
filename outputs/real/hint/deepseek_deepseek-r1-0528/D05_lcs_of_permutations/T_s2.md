To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the sequence from 1 to n. Given the constraints where n can be as large as 10^5, a classic O(n^2) dynamic programming approach is infeasible. Instead, we leverage the fact that both sequences are permutations, allowing us to transform the problem into finding the longest increasing subsequence (LIS) in a derived sequence, which can be efficiently computed in O(n log n) time.

### Approach
1. **Problem Transformation**: 
   - Since both sequences are permutations of 1 to n, each element in the second sequence (b) can be mapped to its position in the first sequence (a). This creates a new sequence (c) where each element represents the index of the corresponding element from b in a.
   
2. **Key Insight**:
   - The LCS of sequences a and b corresponds to the longest subsequence in the transformed sequence (c) that is strictly increasing. This is because any common subsequence must appear in both sequences in the same order, and the indices in sequence a must be in increasing order to maintain the relative order in sequence b.

3. **Efficient LIS Calculation**:
   - The length of the LIS in sequence c gives the length of the LCS. The LIS is computed using a greedy algorithm with binary search, which efficiently processes each element in O(log n) time per element, leading to an overall O(n log n) time complexity.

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
    
    index_in_a = [0] * (n + 1)
    for idx, num in enumerate(a):
        index_in_a[num] = idx
        
    c = [index_in_a[x] for x in b]
    
    tail = []
    for x in c:
        pos = bisect.bisect_left(tail, x)
        if pos == len(tail):
            tail.append(x)
        else:
            tail[pos] = x
            
    print(len(tail))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of two integers, n and m (where m = n), followed by two sequences, a and b, each a permutation of numbers from 1 to n.
2. **Mapping Indices**: We create an array `index_in_a` where each element at position `num` stores the index of `num` in sequence a. This allows O(1) access to the position of any element in a.
3. **Transforming Sequence**: Using `index_in_a`, we transform sequence b into sequence c, where each element in c is the index of the corresponding element from b in sequence a.
4. **Computing LIS**: We compute the length of the longest increasing subsequence (LIS) in sequence c using a dynamic approach with binary search. The `tail` array maintains the smallest possible tail values for increasing subsequences of various lengths. For each element in c, we use binary search to find its position in `tail` and update `tail` accordingly.
5. **Output Result**: The length of `tail` at the end of processing all elements in c gives the length of the LCS, which is printed as the result.

This approach efficiently transforms the LCS problem into an LIS problem, leveraging the properties of permutations and the efficiency of binary search to handle large input sizes.