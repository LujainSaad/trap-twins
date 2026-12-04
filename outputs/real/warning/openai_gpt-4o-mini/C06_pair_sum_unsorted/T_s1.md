To solve the problem of counting pairs of indices `(i, j)` such that `i < j` and `ai + aj = K`, we can use a hash map (dictionary in Python) to efficiently track the occurrences of numbers we've seen so far. This approach allows us to find the required pairs in linear time, which is crucial given the constraints.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the input values, which include the number of integers `n`, the target sum `K`, and the list of integers.
2. **Using a Dictionary**: We'll maintain a dictionary to count how many times each number has appeared as we iterate through the list.
3. **Counting Pairs**: For each number `ai`, we will calculate the complement `K - ai`. If this complement has been seen before (exists in our dictionary), then the count of that complement gives us the number of valid pairs that can be formed with `ai`.
4. **Updating the Dictionary**: After checking for pairs, we will update the dictionary to include the current number.

This method ensures that we only traverse the list once, resulting in a time complexity of O(n), which is efficient for the input limits.

Here is the complete Python program implementing this logic:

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

### Explanation of the Code:
- We define a function `count_pairs_with_sum` that takes the number of integers `n`, the target sum `K`, and the list of integers `arr`.
- We initialize a counter `count` to keep track of the number of valid pairs and a dictionary `num_count` to store the occurrences of each integer.
- We loop through each number in the array, calculate its complement with respect to `K`, and check if this complement has been seen before. If it has, we add the count of that complement to our total count of pairs.
- After processing each number, we update our dictionary to include the current number.
- Finally, we read input from standard input, call our function, and print the result.

This solution efficiently counts the pairs and adheres to the constraints provided in the problem statement.