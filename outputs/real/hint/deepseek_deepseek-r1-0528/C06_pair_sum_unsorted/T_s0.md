To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. The solution must efficiently handle large input sizes, up to 200,000 elements, without resorting to a brute-force O(n^2) approach.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of elements in an array that sum to a target value K. The challenge is to do this efficiently for large arrays.
2. **Intuition**: For each element in the array, we can determine if there exists another element previously encountered such that their sum equals K. This can be efficiently tracked using a frequency dictionary.
3. **Algorithm Selection**: 
   - **Frequency Dictionary**: We use a dictionary to keep track of the frequency of each number encountered so far in the array.
   - **Single Pass**: As we iterate through each element in the array, for the current element `num`, we check how many times the complement `K - num` has been seen before. This count is added to our result. We then update the frequency of the current element in the dictionary.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements in the array. Each dictionary operation (insertion and lookup) is O(1) on average, making the overall complexity linear. The space complexity is O(n) to store the frequency dictionary.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.readline().split()
    if len(data) < 2:
        print(0)
        return
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, sys.stdin.readline().split()))
    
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
1. **Reading Input**: The first line of input is read to get the values of `n` (number of elements) and `K` (target sum). The second line is read to get the array of integers.
2. **Frequency Tracking**: A `defaultdict` is used to keep track of how many times each number has been encountered in the array so far.
3. **Counting Pairs**: For each number in the array:
   - The complement (i.e., `K - current number`) is calculated.
   - The count of how many times this complement has been seen before is added to the result.
   - The current number's frequency in the dictionary is incremented.
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently counts all valid pairs in linear time by leveraging a dictionary for constant-time lookups and updates, making it suitable for large input sizes.