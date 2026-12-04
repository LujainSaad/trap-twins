Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program efficiently counts the pairs using a dictionary to track the occurrences of each number as we iterate through the list.

```python
def count_pairs_with_sum(n, K, arr):
    count = 0
    num_count = {}

    for num in arr:
        complement = K - num
        if complement in num_count:
            count += num_count[complement]
        
        # Update the count of the current number in the dictionary
        if num in num_count:
            num_count[num] += 1
        else:
            num_count[num] = 1

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    arr = list(map(int, data[1].split()))
    
    result = count_pairs_with_sum(n, K, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (the number of integers) and `K` (the target sum). The second line contains the list of integers.

2. **Counting Pairs**:
   - A dictionary `num_count` is used to keep track of how many times each number has been seen so far.
   - For each number in the array, we calculate its complement (the number that, when added to the current number, equals `K`).
   - If the complement exists in `num_count`, it means we have found pairs that sum to `K`, and we increase our count by the number of times the complement has been seen.
   - We then update the count of the current number in the dictionary.

3. **Output**: Finally, the program prints the total count of pairs found.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of integers, since we make a single pass through the list and dictionary operations (insert and lookup) are average O(1).
- The space complexity is O(n) in the worst case, where all numbers are unique.