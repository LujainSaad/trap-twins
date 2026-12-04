To solve this problem, we need to find the length of the longest common subsequence (LCS) between two permutations of the numbers from 1 to n. Given the constraints where n can be as large as 100,000, a traditional dynamic programming approach for LCS (which runs in O(n^2)) is infeasible. Instead, we leverage the fact that both sequences are permutations, allowing us to transform the problem into finding the longest increasing subsequence (LIS) in linear time with binary search (O(n log n)).

### Approach
1. **Problem Transformation**: 
   - Since both sequences are permutations of the same set of numbers, we can map each element in the first sequence to its index. This mapping helps us convert the second sequence into an array of indices corresponding to their positions in the first sequence.
   
2. **Key Insight**: 
   - The problem of finding the LCS between the two sequences reduces to finding the LIS in the transformed array. This is because any common subsequence must appear in both sequences in the same order, which translates to the indices in the transformed array forming an increasing sequence.

3. **Efficient LIS Calculation**:
   - We use a dynamic programming approach combined with binary search to efficiently compute the LIS. The algorithm maintains a list `dp` where `dp[i]` represents the smallest possible tail value for all increasing subsequences of length `i+1`. For each element in the transformed array, we either append it to `dp` if it is larger than the last element in `dp`, or replace the first element in `dp` that is greater than or equal to the current element. This ensures that `dp` remains sorted, allowing binary search operations.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2:2+n]))
    b = list(map(int, data[2+n:2+2*n]))
    
    pos = [0] * (n+1)
    for idx, num in enumerate(a):
        pos[num] = idx
        
    c = [pos[x] for x in b]
    
    dp = []
    for x in c:
        if not dp or x > dp[-1]:
            dp.append(x)
        else:
            low, high = 0, len(dp) - 1
            ans = high
            while low <= high:
                mid = (low + high) // 2
                if dp[mid] >= x:
                    ans = mid
                    high = mid - 1
                else:
                    low = mid + 1
            dp[ans] = x
            
    print(len(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` and `m` (which is equal to `n`), followed by the two sequences `a` and `b`.
2. **Position Mapping**: We create an array `pos` where `pos[num]` stores the index of `num` in the first sequence `a`. This helps in quickly determining the position of any element from the second sequence `b` in the first sequence.
3. **Transforming Sequence**: The second sequence `b` is transformed into an array `c` where each element is replaced by its corresponding index in the first sequence `a`.
4. **Finding LIS**: The transformed array `c` is processed to find the length of the longest increasing subsequence (LIS). The algorithm maintains a dynamic array `dp` that tracks the smallest tail values for increasing subsequences of various lengths. For each element in `c`, if it is larger than the last element in `dp`, it is appended. Otherwise, binary search is used to find the position in `dp` where the element can replace the first larger or equal element, ensuring `dp` remains sorted.
5. **Output Result**: The length of `dp` at the end of processing gives the length of the LCS, which is printed as the result.

This approach efficiently reduces the LCS problem to an LIS problem, leveraging the properties of permutations and binary search to achieve an optimal O(n log n) solution.