To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can utilize a greedy algorithm. The key idea is to always select the request that finishes the earliest, allowing us to maximize the number of requests we can accommodate.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of requests and their respective start and end times.
2. **Sorting**: Sort the requests based on their end times. If two requests have the same end time, the order of start times doesn't matter for our purpose.
3. **Greedy Selection**: Iterate through the sorted list of requests and maintain a variable to track the end time of the last selected request. For each request, if its start time is greater than or equal to the end time of the last selected request, we can select it.
4. **Count the Selections**: Keep a count of how many requests we have selected.

This approach ensures that we can efficiently determine the maximum number of non-overlapping requests in O(n log n) time due to the sorting step, followed by a linear scan.

Here's the complete Python program implementing this logic:

```python
def max_non_overlapping_requests(n, requests):
    # Sort requests by their end time
    requests.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = -1
    
    for start, end in requests:
        # If the current request starts after or when the last selected request ends
        if start >= last_end_time:
            count += 1
            last_end_time = end  # Update the end time to the current request's end time
            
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
- The function `max_non_overlapping_requests` takes the number of requests and a list of tuples representing the start and end times of each request.
- It sorts the requests based on their end times using the `sort` method with a custom key.
- It then iterates through the sorted requests, checking if the current request can be accommodated based on the last selected request's end time.
- The main block reads input, processes it, and prints the result.

### Complexity:
- **Time Complexity**: O(n log n) due to sorting.
- **Space Complexity**: O(n) for storing the requests.

This solution efficiently handles the constraints provided and should work well within the limits specified in the problem statement.