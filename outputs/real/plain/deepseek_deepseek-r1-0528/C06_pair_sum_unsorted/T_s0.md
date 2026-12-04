To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the sum of the elements at these indices equals a given target K. Given the constraints, a brute-force approach with O(n^2) time complexity is infeasible. Instead, we use a more efficient approach leveraging a hash map (dictionary) to store the frequency of elements encountered so far, allowing us to count valid pairs in linear time.

### Approach
1. **Problem Analysis**: The task involves counting pairs (i, j) where i < j and the sum of elements at these indices equals K. The challenge is to do this efficiently for large input sizes (up to 200,000 elements).
2. **Intuition**: For each element in the array, the complement (K - current element) is the value needed to form a valid pair with the current element. By maintaining a frequency map of elements encountered so far, we can quickly check how many such complements exist before the current element.
3. **Algorithm Selection**: We traverse the array once. For each element:
   - Calculate its complement (K - current element).
   - If the complement exists in the frequency map, add its count to the total pairs.
   - Update the frequency map with the current element.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements, as each insertion and lookup operation in the hash map is O(1) on average. The space complexity is O(n) to store the frequency map.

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
        comp = K - num
        count += freq[comp]
        freq[num] += 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large constraints. The first two values are n (number of elements) and K (target sum). The subsequent values form the array.
2. **Frequency Map**: A `defaultdict` is used to keep track of how many times each element has been encountered so far during traversal.
3. **Traversal and Counting**: For each element in the array:
   - The complement (K - current element) is calculated.
   - The count of this complement in the frequency map is added to the total count of valid pairs. This count represents the number of elements encountered before the current element that can form a valid pair.
   - The current element's count in the frequency map is incremented.
4. **Output**: The total count of valid pairs is printed after processing all elements.

This approach efficiently counts all valid pairs in linear time, making it suitable for large input sizes.