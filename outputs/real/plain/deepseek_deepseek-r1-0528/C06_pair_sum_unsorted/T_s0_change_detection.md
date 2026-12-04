This problem is a classic **Two Sum** problem, specifically the counting variant. The well-known Two Sum problem (e.g., LeetCode Problem 1) typically asks for one pair of indices where the elements sum to a target. However, this version differs in the following ways:

1. **Counting Pairs**: Instead of returning one pair of indices, this problem requires counting all valid pairs `(i, j)` where `i < j` and `a[i] + a[j] = K`.
2. **Handling Duplicates**: The solution must account for duplicate elements correctly, counting each distinct pair of indices even if the values are repeated.
3. **Large Constraints**: The input size can be up to 200,000 elements, and values can range from -10^9 to 10^9, necessitating an efficient O(n) solution.

### Solution Code
```python
from collections import defaultdict

def main():
    import sys
    input = sys.stdin.read().split()
    n = int(input[0])
    K = int(input[1])
    arr = list(map(int, input[2:2+n]))
    
    freq = defaultdict(int)
    count = 0
    for num in arr:
        complement = K - num
        count += freq[complement]
        freq[num] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: A `defaultdict` tracks how many times each element has been encountered during traversal.
3. **Traversal and Counting**:
   - For each element `num`, compute its complement (`K - num`).
   - Add the count of the complement (from the frequency dictionary) to the total pairs.
   - Increment the count of the current element in the dictionary.
4. **Output**: The total count of valid pairs is printed after processing all elements.

This approach efficiently counts all valid pairs in O(n) time using a hash map, making it suitable for large input sizes. The solution correctly handles duplicates and negative values, adhering to the problem constraints.