To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can use a greedy algorithm approach. The key idea is to always select the request that ends the earliest, which allows us to leave as much room as possible for subsequent requests.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of requests and their respective start and end times.
2. **Sorting**: We will sort the requests based on their end times. If two requests have the same end time, it doesn't matter which one we choose first since they cannot overlap.
3. **Greedy Selection**: We will iterate through the sorted list of requests and select a request if its start time is greater than or equal to the end time of the last selected request.
4. **Count the Selections**: We will maintain a count of the selected requests and print this count at the end.

Here is the complete Python program implementing the above logic:

```python
def max_non_overlapping_requests(n, requests):
    # Sort requests based on their end times
    requests.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = -1
    
    for start, end in requests:
        if start >= last_end_time:
            count += 1
            last_end_time = end
            
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    requests = []
    
    for i in range(1, n + 1):
        s, e = map(int, data[i].split())
        requests.append((s, e))
    
    result = max_non_overlapping_requests(n, requests)
    print(result)
```

### Explanation of the Code:
- We define a function `max_non_overlapping_requests` that takes the number of requests and a list of tuples representing the requests.
- We sort the requests based on their end times using the `sort` method with a custom key.
- We initialize `count` to keep track of the number of non-overlapping requests and `last_end_time` to track the end time of the last selected request.
- We iterate through each request, checking if the start time of the current request is greater than or equal to `last_end_time`. If it is, we select this request, increment the count, and update `last_end_time`.
- Finally, we read the input, call the function, and print the result.

### Complexity:
- The sorting step takes \(O(n \log n)\) and the iteration takes \(O(n)\), making the overall time complexity \(O(n \log n)\), which is efficient given the constraints. The space complexity is \(O(n)\) due to storing the requests.