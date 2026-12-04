To solve the problem of selecting the maximum number of non-overlapping booking requests for a hall, we can utilize a greedy algorithm approach. The key idea is to always select the request that finishes the earliest, which allows us to leave as much room as possible for subsequent requests.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We first read the number of requests and their respective start and end times.
2. **Sorting**: We sort the requests based on their end times. This is crucial because it allows us to efficiently determine which requests can be accommodated without overlapping.
3. **Greedy Selection**: We iterate through the sorted list of requests, maintaining a variable to track the end time of the last selected request. For each request, if its start time is greater than or equal to the end time of the last selected request, we can select it.
4. **Counting**: We maintain a count of the selected requests and print this count as the result.

Here is the complete Python program implementing the above logic:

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
    
    # Sort requests by their end time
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
- We read all input at once for efficiency, especially given the constraints.
- We parse the number of requests and their respective time intervals.
- The requests are sorted by their end times using a lambda function.
- We then iterate through the sorted requests, checking if the current request can be accommodated based on the last selected request's end time.
- Finally, we print the total count of non-overlapping requests.

### Complexity:
- **Time Complexity**: O(n log n) due to the sorting step.
- **Space Complexity**: O(n) for storing the requests.

This approach efficiently handles the maximum constraints provided in the problem statement.