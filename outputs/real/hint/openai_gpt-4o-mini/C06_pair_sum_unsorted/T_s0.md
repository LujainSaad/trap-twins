Here's a complete Python program that solves the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai + aj = K`. The program efficiently uses a dictionary to keep track of the occurrences of each number as it iterates through the list, allowing it to count valid pairs in linear time.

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

### Explanation of the Code:

1. **Function Definition**: The function `count_pairs_with_sum` takes three parameters: `n` (the number of integers), `K` (the target sum), and `arr` (the list of integers).

2. **Initialization**: We initialize `count` to zero, which will hold the number of valid pairs. We also create a dictionary `num_count` to store the frequency of each number encountered.

3. **Iterating through the Array**:
   - For each number in the array, we calculate its complement with respect to `K` (i.e., `K - num`).
   - If this complement exists in `num_count`, it means we have found pairs that sum up to `K`, and we add the count of this complement to our `count`.
   - We then update the frequency of the current number in `num_count`.

4. **Input Handling**: The program reads input from standard input, splits it into lines, and processes the first line to extract `n` and `K`, and the second line to get the list of integers.

5. **Output**: Finally, the result is printed, which is the total count of pairs found.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of elements in the input list. This is efficient given the constraints.
- The space complexity is also O(n) in the worst case, due to the storage of elements in the dictionary.