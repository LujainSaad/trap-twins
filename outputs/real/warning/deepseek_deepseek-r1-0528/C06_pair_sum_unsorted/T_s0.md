To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. Given the constraints, a brute-force approach with O(n^2) time complexity is infeasible. Instead, we use a frequency dictionary to efficiently count valid pairs in linear time.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of distinct indices (i, j) where i < j and the sum of elements at these indices equals K. The constraints specify that n can be as large as 200,000, making an O(n^2) solution impractical.
2. **Intuition**: For each element `a` in the array, the complementary element needed to form the sum K is `K - a`. By tracking the frequency of each element in the array, we can efficiently determine how many such complementary pairs exist.
3. **Algorithm Selection**: 
   - **Frequency Dictionary**: We first traverse the array to build a frequency dictionary where each key is an element from the array, and the value is its count.
   - **Pair Counting**: For each distinct element `num` in the dictionary:
     - Calculate the complement `other = K - num`.
     - If `other` is present in the dictionary:
       - If `num` equals `other`, the number of valid pairs is the combination of choosing 2 out of the count of `num` (i.e., `count * (count - 1) // 2`).
       - If `num` is less than `other`, the number of valid pairs is the product of the counts of `num` and `other` (to avoid double counting, we only process pairs where `num < other`).
4. **Complexity Analysis**: 
   - **Time Complexity**: O(n) for building the frequency dictionary and O(n) for processing each distinct element. Since each dictionary operation is O(1) on average, the overall complexity is O(n).
   - **Space Complexity**: O(n) for storing the frequency dictionary.

### Solution Code
```python
import sys
from collections import defaultdict

def main():
    data = sys.stdin.readline().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, sys.stdin.readline().split()))
    
    freq = defaultdict(int)
    for num in arr:
        freq[num] += 1
        
    total = 0
    for num in freq:
        other = K - num
        if other in freq:
            if num == other:
                total += freq[num] * (freq[num] - 1) // 2
            elif num < other:
                total += freq[num] * freq[other]
                
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains integers `n` (number of elements) and `K` (target sum). The second line contains the array elements.
2. **Frequency Dictionary**: We use a `defaultdict` to count occurrences of each element in the array. This allows O(1) average time complexity for lookups and updates.
3. **Counting Valid Pairs**: For each distinct element `num` in the dictionary:
   - **Complement Check**: Calculate `other = K - num`. If `other` exists in the dictionary:
     - **Same Element Handling**: If `num` equals `other`, the valid pairs are all combinations of two distinct indices from the `count` of `num` (computed as `count * (count - 1) // 2`).
     - **Different Elements Handling**: If `num` is less than `other`, the valid pairs are the product of the counts of `num` and `other` (to count each unique pair once).
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently counts all valid pairs in linear time, leveraging the frequency dictionary to avoid the O(n^2) complexity of a brute-force solution.