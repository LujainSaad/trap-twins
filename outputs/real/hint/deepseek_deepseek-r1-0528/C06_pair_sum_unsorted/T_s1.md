To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. The challenge is to do this efficiently given the constraints where the number of elements can be as large as 200,000, making a brute-force O(n^2) solution infeasible.

### Approach
1. **Problem Analysis**: The problem requires counting pairs of elements in an array that sum to a target value K. The straightforward approach of checking all possible pairs would be too slow for large inputs (O(n^2) time complexity). Instead, we use a frequency dictionary to count occurrences of each number in the array, allowing us to efficiently compute the number of valid pairs in linear time relative to the number of distinct elements.

2. **Intuition**: For each distinct number `a` in the array, we compute the complementary number `b = K - a`. The number of valid pairs involving `a` and `b` depends on whether `a` and `b` are distinct or the same:
   - **Distinct Numbers (a < b)**: The total pairs is the product of the frequencies of `a` and `b`.
   - **Same Numbers (a == b)**: The total pairs is the combination of choosing 2 elements from `freq[a]` elements, calculated as `freq[a] * (freq[a] - 1) // 2`.

3. **Algorithm Selection**: 
   - **Frequency Dictionary**: We first traverse the array to build a dictionary where keys are the distinct elements and values are their frequencies.
   - **Iterate Over Distinct Elements**: For each distinct element `a`, compute `b = K - a`. If `a < b` and `b` exists in the dictionary, add `freq[a] * freq[b]` to the total. If `a == b`, add the combination `freq[a] * (freq[a] - 1) // 2` to the total. This ensures each pair is counted exactly once without duplication.

4. **Complexity Analysis**: 
   - **Time Complexity**: O(n) for building the frequency dictionary and O(m) for processing distinct elements, where m is the number of distinct elements (m ≤ n). Thus, the overall complexity is O(n).
   - **Space Complexity**: O(n) for storing the frequency dictionary.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
        
    total_pairs = 0
    for a in freq:
        b = K - a
        if a < b:
            if b in freq:
                total_pairs += freq[a] * freq[b]
        elif a == b:
            total_pairs += freq[a] * (freq[a] - 1) // 2
            
    print(total_pairs)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: We traverse the array to populate a dictionary where each key is a unique element from the array, and the value is its frequency (count of occurrences).
3. **Counting Valid Pairs**: For each distinct element `a` in the dictionary:
   - **Case 1 (a < b)**: If the complementary value `b = K - a` exists in the dictionary and `a` is less than `b`, the number of valid pairs is the product of their frequencies.
   - **Case 2 (a == b)**: If `a` is equal to `b`, the number of valid pairs is the combination of choosing any two distinct indices from the `freq[a]` occurrences of `a`, calculated as `freq[a] * (freq[a] - 1) // 2`.
4. **Output Result**: The total count of valid pairs is printed.

This approach efficiently counts all valid pairs by leveraging a frequency dictionary and careful handling of distinct and same elements, ensuring optimal performance even for large input sizes.