This problem is a well-known variant of the **Two Sum** problem. The classic Two Sum problem typically asks to find one pair of indices (i, j) such that `a[i] + a[j] = K` (or return the indices). However, this specific version differs in the following ways:

### Differences from Classic Two Sum:
1. **Counting All Pairs**:
   - The classic Two Sum usually returns the first pair of indices found (or just one pair).
   - Here, we must count **all possible pairs** of indices (i, j) where `i < j` and `a[i] + a[j] = K`.

2. **Handling Duplicates**:
   - In the classic problem, duplicates might not affect the solution since we stop after finding one pair.
   - Here, duplicates must be accounted for, as multiple pairs can be formed with duplicate values (e.g., `[3, 3, 3]` with `K=6` yields 3 pairs).

3. **Performance Constraints**:
   - The input size can be up to 200,000 elements, requiring an O(n) solution.
   - The classic Two Sum might accept O(n²) for small inputs, but here efficiency is critical.

### Solution Approach:
The solution uses a **frequency dictionary** to efficiently count pairs:
1. **Traverse the Array**: For each element `num`, compute the complement `need = K - num`.
2. **Check Frequency**: If `need` exists in the dictionary, add its frequency to the total count.
3. **Update Dictionary**: Increment the frequency of the current `num` for future checks.

This approach runs in **O(n)** time and handles duplicates and large inputs efficiently.

```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = {}
    count = 0
    for num in arr:
        need = K - num
        if need in freq:
            count += freq[need]
        freq[num] = freq.get(num, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```