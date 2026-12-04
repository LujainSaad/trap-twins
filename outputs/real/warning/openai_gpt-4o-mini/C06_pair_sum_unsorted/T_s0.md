To solve the problem of counting pairs of indices (i, j) such that the sum of the elements at those indices equals a given target K, we can utilize a hash map (dictionary in Python) to efficiently track the occurrences of each number as we iterate through the list. This approach allows us to achieve a time complexity of O(n), which is suitable given the constraints.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: Read the number of integers `n` and the target sum `K`. Then read the list of integers.
2. **Using a Dictionary**: As we iterate through the list, we will maintain a dictionary that counts how many times each number has been seen so far.
3. **Counting Pairs**: For each number `ai`, we calculate the complement `K - ai`. If this complement has been seen before (exists in the dictionary), it means there are pairs that can be formed with `ai` and each occurrence of the complement. We add the count of the complement to our total pairs count.
4. **Updating the Dictionary**: After checking for pairs, we update the dictionary to include the current number.

Here is the complete Python program implementing the above logic:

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
- The function `count_pairs_with_sum` takes the number of integers `n`, the target sum `K`, and the list of integers `arr`.
- We initialize `count` to keep track of the number of valid pairs and `num_count` as a dictionary to store the counts of each number encountered.
- For each number in the array, we calculate its complement with respect to `K` and check if this complement has been seen before. If it has, we add the number of times it has been seen to our count.
- After checking for pairs, we update the count of the current number in the dictionary.
- Finally, we read input, call the function, and print the result.

This solution efficiently counts the pairs in linear time, making it suitable for the input size constraints.