To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. The solution involves efficiently checking for pairs without resorting to a brute-force approach, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of distinct indices (i, j) where i < j and the sum of the elements at these indices equals K. Given the constraints (n can be as large as 200,000), a brute-force O(n^2) solution is infeasible.
2. **Intuition**: For each element in the array, we can determine if there exists another element encountered so far such that their sum equals K. This can be efficiently managed using a dictionary to keep track of the frequency of elements we have processed.
3. **Algorithm Selection**: 
   - **Frequency Dictionary**: We use a dictionary to maintain the count of each element encountered during traversal.
   - **Complement Check**: For each element `num` in the array, compute the complement `need = K - num`. If `need` is present in the dictionary, it means there are `freq[need]` elements that can pair with `num` to sum to K.
   - **Update Frequency**: After processing each element, update its frequency in the dictionary to include it in future checks.
4. **Complexity Analysis**: The algorithm processes each element exactly once, performing dictionary operations (insertion and lookup) in average O(1) time. Thus, the overall time complexity is O(n), which is optimal for the given constraints.

### Solution Code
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

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: A dictionary `freq` is initialized to keep track of how many times each element has been encountered during traversal.
3. **Traversal and Pair Counting**: For each element `num` in the array:
   - **Complement Calculation**: The complement `need = K - num` is calculated. If `need` exists in `freq`, it indicates that there are `freq[need]` elements encountered before `num` that can form valid pairs with `num`.
   - **Update Count**: The count of valid pairs is incremented by the frequency of `need`.
   - **Update Frequency**: The frequency of the current element `num` is updated in the dictionary to include it in future checks.
4. **Output Result**: After processing all elements, the total count of valid pairs is printed.

This approach efficiently counts all valid pairs in linear time, leveraging dictionary operations for constant-time lookups and updates, making it suitable for large input sizes.