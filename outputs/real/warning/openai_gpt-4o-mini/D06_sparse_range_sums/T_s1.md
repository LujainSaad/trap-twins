To solve the problem of managing a large array with potentially billions of elements while efficiently processing updates and queries, we can utilize a dictionary to simulate the array. This approach allows us to only store non-zero values, which is efficient given the constraints.

Here's a breakdown of the solution:

1. **Data Structure**: We will use a dictionary to store only the non-zero values of the array. The keys will represent the indices of the array, and the values will represent the corresponding values at those indices.

2. **Processing Queries**:
   - For the update query (`1 p x`), we will add `x` to the value at index `p`. If the index `p` does not exist in the dictionary, we will initialize it.
   - For the sum query (`2 l r`), we will iterate through the range from `l` to `r`, summing the values stored in the dictionary. If an index is not present in the dictionary, it means its value is zero.

3. **Efficiency**: This approach is efficient in terms of both time and space. The dictionary allows for average O(1) time complexity for updates, and the sum query will take O(m) time where m is the number of indices in the range that have been updated (which is usually much smaller than n).

Here's the complete Python program implementing the above logic:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, q = map(int, data[0].split())
    array = {}
    
    results = []
    
    for i in range(1, q + 1):
        query = data[i].split()
        if query[0] == '1':
            # Update query
            p = int(query[1])
            x = int(query[2])
            if p in array:
                array[p] += x
            else:
                array[p] = x
        elif query[0] == '2':
            # Sum query
            l = int(query[1])
            r = int(query[2])
            total_sum = 0
            for index in range(l, r + 1):
                if index in array:
                    total_sum += array[index]
            results.append(total_sum)
    
    # Print all results for the sum queries
    print('\n'.join(map(str, results)))

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read all input at once for efficiency, especially since the number of queries can be large.
- We maintain a dictionary `array` to store the non-zero values.
- For each query, we either update the dictionary or compute the sum over the specified range.
- Finally, we print all results for the sum queries at once to minimize the number of print calls, which can be a performance bottleneck.

This solution efficiently handles the constraints provided in the problem statement.