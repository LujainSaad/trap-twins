To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can use a greedy algorithm. The key idea is to always select the request that finishes the earliest, which allows us to leave as much room as possible for subsequent requests.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the number of requests and their respective start and end times.
2. **Sorting**: We will sort the requests based on their end times. If two requests have the same end time, we can keep their order as is since they won't conflict.
3. **Greedy Selection**: We will iterate through the sorted requests and select a request if its start time is greater than or equal to the end time of the last selected request.
4. **Count the Selected Requests**: We will maintain a count of how many requests we have selected.

Here is the complete Python program implementing this approach:

```python
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    requests = []
    
    for i in range(1, n + 1):
        s, e = map(int, data[i].split())
        requests.append((s, e))
    
    # Sort requests by end time
    requests.sort(key=lambda x: x[1])
    
    count = 0
    last_end_time = -1
    
    for start, end in requests:
        if start >= last_end_time:
            count += 1
            last_end_time = end
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

- We read all input at once and split it into lines for processing.
- The first line contains the number of requests `n`, and the subsequent lines contain the start and end times of each request.
- We store each request as a tuple `(start, end)` in a list called `requests`.
- We sort the list of requests by their end times using the `sort` method with a custom key.
- We initialize `count` to keep track of the number of non-overlapping requests and `last_end_time` to track the end time of the last selected request.
- We iterate through the sorted requests, and for each request, we check if it can be selected (i.e., its start time is greater than or equal to `last_end_time`). If it can be selected, we increment the count and update `last_end_time`.
- Finally, we print the count of selected requests.

This solution is efficient with a time complexity of O(n log n) due to sorting, followed by a linear scan O(n), making it suitable for the input limits provided.