To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can utilize a greedy algorithm. The key idea is to always select the request that finishes the earliest, which allows us to leave as much room as possible for subsequent requests.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the number of requests and their respective start and end times.
2. **Sorting**: Sort the requests based on their end times. If two requests have the same end time, the order of start times does not matter for our purpose.
3. **Greedy Selection**: Iterate through the sorted list of requests and select a request if its start time is greater than or equal to the end time of the last selected request.
4. **Count**: Keep a count of the selected requests.

The following Python code implements this approach:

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
    
    # Sort requests by their end time (e)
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
- We read all input at once and split it into lines.
- The first line contains the number of requests `n`, and the subsequent lines contain the start and end times of each request.
- We store the requests as tuples in a list and sort this list based on the end times.
- We initialize a counter `count` to keep track of the number of non-overlapping requests and a variable `last_end_time` to track the end time of the last selected request.
- We iterate through the sorted requests and select a request if its start time is greater than or equal to `last_end_time`. If selected, we update `last_end_time` to the end time of the current request.
- Finally, we print the count of selected requests.

### Complexity:
- The sorting step takes \(O(n \log n)\), and the iteration through the requests takes \(O(n)\), making the overall time complexity \(O(n \log n)\), which is efficient given the constraints.