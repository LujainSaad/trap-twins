Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program efficiently counts the pairs using a dictionary to track the occurrences of each number as we iterate through the list.

```python
def count_pairs_with_sum(n, K, arr):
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
    
    result = count_pairs_with_sum(n, K, arr)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (the number of integers) and `K` (the target sum). The second line contains the list of integers.

2. **Counting Pairs**:
   - We initialize a `count` variable to keep track of the number of valid pairs.
   - We use a dictionary `num_count` to store the frequency of each number encountered so far.
   - For each number in the array, we calculate its complement (i.e., `K - num`). If this complement has been seen before (exists in `num_count`), it means we can form pairs with all occurrences of this complement.
   - We then update the count of the current number in the dictionary.

3. **Output**: Finally, the program prints the total count of pairs that sum up to `K`.

### Complexity:
- The time complexity of this solution is O(n) because we traverse the list of numbers once.
- The space complexity is also O(n) in the worst case, where all numbers are unique and stored in the dictionary. 

This approach is efficient and suitable for the input constraints provided.