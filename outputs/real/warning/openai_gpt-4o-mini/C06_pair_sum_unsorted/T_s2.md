To solve the problem of counting pairs of indices (i, j) such that \( i < j \) and \( a[i] + a[j] = K \), we can utilize a hash map (or dictionary in Python) to efficiently track the occurrences of each number as we iterate through the list. This approach allows us to achieve a time complexity of \( O(n) \), which is suitable given the constraints.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: Read the number of integers \( n \) and the target sum \( K \). Then read the list of integers.
2. **Using a Dictionary**: As we iterate through the list, for each number \( a[i] \), we calculate the complement \( K - a[i] \). We check how many times this complement has been seen so far (using our dictionary).
3. **Counting Pairs**: For each number, the count of pairs that can be formed with it is equal to the number of times its complement has been seen before it.
4. **Updating the Dictionary**: After checking for pairs, we update the dictionary to include the current number.

This method ensures that we only traverse the list once, making it efficient for large inputs.

Here's the complete Python program implementing this logic:

```python
def count_pairs_with_sum(n, K, arr):
    count = 0
    num_count = {}

    for number in arr:
        complement = K - number
        if complement in num_count:
            count += num_count[complement]
        
        if number in num_count:
            num_count[number] += 1
        else:
            num_count[number] = 1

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
- The function `count_pairs_with_sum` takes the number of elements \( n \), the target sum \( K \), and the list of integers `arr`.
- We initialize a counter `count` to keep track of valid pairs and a dictionary `num_count` to store the frequency of each number encountered.
- For each number in the list:
  - We compute its complement with respect to \( K \).
  - If the complement exists in our dictionary, we add its count to our total pairs count.
  - We then update the dictionary with the current number.
- Finally, we read input, call our function, and print the result.

This solution efficiently counts the pairs while maintaining clarity and simplicity in the code.