Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that `i < j` and `a[i] + a[j] = K`. The program efficiently uses a dictionary to keep track of the counts of the numbers seen so far, allowing us to determine how many valid pairs can be formed as we iterate through the list.

```python
def count_pairs_with_target_sum(n, K, arr):
    count = 0
    num_count = {}

    for num in arr:
        complement = K - num
        if complement in num_count:
            count += num_count[complement]
        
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
    
    result = count_pairs_with_target_sum(n, K, arr)
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The function `count_pairs_with_target_sum` takes three parameters: the number of integers `n`, the target sum `K`, and the list of integers `arr`.
2. **Dictionary for Counting**: We use a dictionary `num_count` to keep track of how many times each number has been seen as we iterate through the list.
3. **Iterating Through the List**: For each number in the list:
   - We calculate its complement with respect to `K` (i.e., `K - num`).
   - If this complement has been seen before (exists in `num_count`), it means we can form pairs with all occurrences of that complement.
   - We then update the count of the current number in the dictionary.
4. **Input Handling**: The program reads input from standard input, which is suitable for competitive programming environments.
5. **Output**: Finally, it prints the total count of valid pairs.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of integers, because we make a single pass through the list.
- The space complexity is O(n) in the worst case, where all numbers are unique. 

This approach is efficient and works well within the given constraints.