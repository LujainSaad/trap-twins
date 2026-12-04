To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices equals a given target K. Given the constraints, a brute-force approach with O(n^2) time complexity is infeasible. Instead, we use a frequency dictionary to efficiently count valid pairs in linear time.

### Approach
1. **Frequency Dictionary Construction**: We first traverse the input array to build a frequency dictionary where each key is an element from the array, and the value is the count of occurrences of that element.
2. **Pair Counting**: For each distinct element `num` in the frequency dictionary:
   - **Case 1 (num < complement)**: Calculate the complement as `K - num`. If the complement exists in the dictionary, the number of valid pairs is the product of the frequencies of `num` and the complement.
   - **Case 2 (num == complement)**: Here, the number of valid pairs is the combination of choosing 2 elements from `freq[num]` elements, i.e., `freq[num] * (freq[num] - 1) // 2`.
   - **Case 3 (num > complement)**: Skip to avoid double-counting pairs, as they would have been processed when the smaller element was encountered.

This approach efficiently counts all valid pairs by leveraging the frequency dictionary and handling symmetric pairs only once, ensuring optimal performance.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
        
    total = 0
    for num in freq:
        comp = K - num
        if num < comp:
            if comp in freq:
                total += freq[num] * freq[comp]
        elif num == comp:
            total += (freq[num] * (freq[num] - 1)) // 2
            
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of elements) and `K` (target sum). The subsequent values form the array.
2. **Frequency Dictionary**: We iterate through the array to populate a dictionary where each key is an array element, and the value is its frequency.
3. **Counting Pairs**: For each unique element `num`:
   - If `num` is less than its complement (`K - num`), and the complement exists in the dictionary, the product of their frequencies is added to the total.
   - If `num` equals its complement, the number of valid pairs is the combination of any two occurrences of `num`, calculated as `freq[num] * (freq[num] - 1) // 2`.
   - Elements greater than their complements are skipped to prevent double-counting.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the constraints by minimizing the number of operations through the use of a frequency dictionary and careful pair counting, ensuring optimal performance even for large input sizes.