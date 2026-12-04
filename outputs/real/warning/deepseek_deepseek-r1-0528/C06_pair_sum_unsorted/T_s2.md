To solve this problem, we need to count the number of pairs of indices (i, j) in an array such that i < j and the sum of the elements at these indices equals a given target K. The solution must efficiently handle large input sizes, up to 200,000 elements, which necessitates an optimal approach to avoid the O(n^2) time complexity of a brute-force solution.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and `a[i] + a[j] = K`. Given the constraints, a brute-force approach checking all possible pairs is infeasible for large n (up to 200,000). Instead, we use a hash map (dictionary) to store the frequency of elements encountered so far, allowing us to efficiently check for the complement (K - current element) in constant time.

2. **Intuition**: For each element in the array, the complement (K - current element) is the value needed to form the target sum K with the current element. By maintaining a frequency count of elements we have already processed, we can quickly determine how many such complements exist, thus counting valid pairs where the current element and a previously processed element sum to K.

3. **Algorithm Selection**: 
   - **Frequency Dictionary**: We use a dictionary to keep track of the number of times each element has been encountered as we iterate through the array.
   - **Single Pass**: For each element in the array:
     - Calculate its complement (K - current element).
     - If the complement exists in the dictionary, increment the count by the frequency of the complement.
     - Update the dictionary with the current element's frequency.
   
4. **Complexity Analysis**: 
   - **Time Complexity**: O(n), where n is the number of elements in the array. Each element is processed once, and dictionary operations (insertion and lookup) are O(1) on average.
   - **Space Complexity**: O(n), due to the storage required for the frequency dictionary, which in the worst case holds all distinct elements of the array.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = {}
    count = 0
    for num in arr:
        comp = K - num
        if comp in freq:
            count += freq[comp]
        freq[num] = freq.get(num, 0) + 1
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read all at once for efficiency, especially given the large potential size. The first two values are the number of elements (n) and the target sum (K). The subsequent values form the array of integers.
2. **Frequency Dictionary**: A dictionary `freq` is used to store the count of each number encountered during the iteration.
3. **Iterating Through Array**: For each number in the array:
   - The complement (K - current number) is calculated.
   - If the complement exists in `freq`, the count of valid pairs is increased by the frequency of the complement.
   - The current number's count in `freq` is updated (incremented by 1).
4. **Output Result**: The total count of valid pairs is printed after processing all elements.

This approach efficiently counts all valid pairs in linear time, leveraging the constant-time operations of a hash map to handle the large input constraints optimally.