Here's a complete Python program that solves the problem of counting the number of ways an inspector can pick a run of consecutive bus stops such that the total number of tickets sold in that run equals exactly K.

```python
def count_ways(n, K, tickets):
    count = 0
    current_sum = 0
    prefix_sum = {0: 1}  # To handle the case when current_sum equals K directly

    for ticket in tickets:
        current_sum += ticket
        
        # Check if there exists a prefix sum that would make the current_sum equal to K
        if (current_sum - K) in prefix_sum:
            count += prefix_sum[current_sum - K]
        
        # Update the prefix sum count
        if current_sum in prefix_sum:
            prefix_sum[current_sum] += 1
        else:
            prefix_sum[current_sum] = 1

    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    tickets = list(map(int, data[1].split()))
    
    result = count_ways(n, K, tickets)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains `n` (number of stops) and `K` (target ticket count). The second line contains the list of tickets sold at each stop.

2. **Counting Ways**:
   - We maintain a `current_sum` to keep track of the cumulative tickets sold as we iterate through the stops.
   - We use a dictionary `prefix_sum` to count occurrences of each cumulative sum encountered so far. This helps in determining how many times a certain sum has been seen, which is crucial for finding the number of valid subarrays.
   - For each stop, we check if there exists a prefix sum that, when subtracted from the `current_sum`, equals `K`. If such a prefix sum exists, it means there are subarrays that sum to `K`, and we add the count of those prefix sums to our total count.

3. **Output**: Finally, the program prints the total count of ways to select the runs of stops that sum to exactly `K`.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of stops, since we are iterating through the list of tickets once.
- The space complexity is O(n) in the worst case due to the storage of prefix sums in the dictionary. 

This approach efficiently counts the number of valid subarrays using a prefix sum technique, making it suitable for the problem's constraints.