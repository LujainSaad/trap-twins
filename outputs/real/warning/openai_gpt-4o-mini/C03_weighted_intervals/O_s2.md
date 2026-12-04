To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can utilize a greedy algorithm. The key idea is to always select the request that finishes the earliest, which allows us to maximize the number of requests we can accommodate.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the number of requests and their respective start and end times.
2. **Sorting**: We will sort the requests based on their end times. If two requests have the same end time, the order of start times does not matter for our purpose.
3. **Greedy Selection**: We will iterate through the sorted list of requests and maintain a variable to track the end time of the last selected request. For each request, if its start time is greater than or equal to the end time of the last selected request, we can select it.
4. **Counting**: We will keep a count of how many requests we have selected.

Here is the complete Python program implementing this approach:

```python
def max_non_overlapping_requests(n, requests):
    # Sort requests by their end times
    requests.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = -1  # Initialize to a time before any request can start
    
    for start, end in requests:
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
- We define a function `max_non_overlapping_requests` that takes the number of requests and a list of tuples (each representing a request's start and end times).
- We sort the requests based on their end times using `requests.sort(key=lambda x: x[1])`.
- We initialize `count` to keep track of the number of non-overlapping requests and `last_end_time` to track the end time of the last selected request.
- We iterate through each request, checking if it can be selected based on its start time compared to `last_end_time`.
- Finally, we read input from standard input, parse it, and call our function to get the result, which we then print.

This solution efficiently handles the constraints and provides the correct output for the maximum number of non-overlapping requests.