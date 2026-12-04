Here's a complete Python program that solves the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K. The program efficiently counts the pairs using a dictionary to track the occurrences of each number as it iterates through the list.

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

1. **Function Definition**: The function `count_pairs_with_sum` takes three parameters: the number of integers `n`, the target sum `K`, and the list of integers `arr`.

2. **Dictionary for Counting**: A dictionary `num_count` is used to keep track of how many times each number has been seen so far as we iterate through the list.

3. **Iterating through the List**: For each number in the list:
   - Calculate its complement with respect to K (`complement = K - num`).
   - If the complement exists in `num_count`, it means there are pairs that can be formed with the current number and the previously seen numbers that equal K. The count of such pairs is added to `count`.
   - Update the count of the current number in the dictionary.

4. **Input Handling**: The program reads from standard input, which is suitable for competitive programming. It splits the input into lines and processes the first line to get `n` and `K`, and the second line to get the list of integers.

5. **Output**: Finally, it prints the total count of pairs found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of integers, since we are making a single pass through the list.
- **Space Complexity**: O(n) in the worst case for the dictionary storing counts of numbers. 

This solution is efficient and works well within the provided constraints.