Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program efficiently counts the pairs using a dictionary to track the occurrences of each number.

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
   - For each number in the array, the program calculates its complement (i.e., `K - num`).
   - If the complement exists in `num_count`, it means there are pairs that can be formed with the current number and the complement, and the count of such pairs is added to the total count.
   - The current number is then added to the dictionary or its count is incremented.

3. **Output**: Finally, the total count of pairs is printed.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 integers).
- The space complexity is also O(n) in the worst case, where all numbers are unique.