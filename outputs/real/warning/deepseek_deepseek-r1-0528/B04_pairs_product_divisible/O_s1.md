To solve this problem, we need to count the number of pairs of indices (i, j) such that i < j and the sum of the elements at these indices is divisible by a given integer k. The solution involves efficiently checking pairs of elements in the array without resorting to a brute-force approach, which would be computationally expensive for large inputs.

### Approach
1. **Problem Analysis**: The problem requires counting pairs (i, j) where i < j and (a_i + a_j) is divisible by k. This translates to (a_i + a_j) % k == 0, which can be rewritten as (a_i % k + a_j % k) % k == 0. This means for each element a_i, we need to find elements a_j such that (a_j % k) = (k - (a_i % k)) % k.

2. **Key Insight**: For each element in the array, we can compute its remainder when divided by k. The complement of this remainder (i.e., (k - remainder) % k) is what we need to look for in other elements to form a valid pair. 

3. **Efficient Counting**: We use a dictionary to keep track of the frequency of each remainder encountered so far. As we iterate through the array, for each element, we check the dictionary for the count of elements that have the complement remainder. This count is added to the total number of valid pairs. The current element's remainder is then added to the dictionary for future checks.

4. **Complexity Analysis**: The algorithm processes each element exactly once, performing constant-time operations (dictionary lookups and updates) for each element. Thus, the time complexity is O(n), where n is the number of elements in the array. The space complexity is O(n) due to the dictionary storing remainder frequencies.

### Solution Code
```python
from collections import defaultdict

def main():
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    freq = defaultdict(int)
    total = 0
    for num in arr:
        r = num % k
        comp = (k - r) % k
        total += freq[comp]
        freq[r] += 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains two integers, n (number of elements) and k (divisor). The second line contains n integers representing the array elements.
2. **Initialization**: A dictionary `freq` is initialized to keep track of the frequency of each remainder when array elements are divided by k. The variable `total` is initialized to 0 to store the count of valid pairs.
3. **Processing Elements**: For each element in the array:
   - Compute its remainder `r` when divided by k.
   - Calculate the complement remainder `comp` as `(k - r) % k`.
   - Add the count of elements with the complement remainder (from `freq`) to `total`.
   - Update the frequency of the current remainder `r` in the dictionary.
4. **Output Result**: After processing all elements, the total count of valid pairs is printed.

This approach efficiently counts the valid pairs by leveraging the properties of modular arithmetic and a dictionary for constant-time lookups and updates, ensuring optimal performance even for large input sizes.