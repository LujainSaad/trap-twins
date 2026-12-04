Here's a complete Python program that solves the problem of counting the number of ways an inspector can pick a non-empty run of consecutive bus stops such that the total number of tickets sold in that run equals exactly K.

```python
def count_ways(n, K, tickets):
    count = 0
    current_sum = 0
    prefix_sum = {0: 1}  # To handle the case when the sum equals K from the start

    for ticket in tickets:
        current_sum += ticket
        
        # Check if there exists a prefix sum that would make the current sum equal to K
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

1. **Input Handling**: The program reads input from standard input. The first line contains `n` (the number of stops) and `K` (the exact number of tickets to count). The second line contains the list of tickets sold at each stop.

2. **Counting Ways**: The function `count_ways` uses a prefix sum approach:
   - It maintains a running total of tickets sold (`current_sum`).
   - It uses a dictionary (`prefix_sum`) to keep track of how many times each prefix sum has occurred.
   - For each stop, it checks if there exists a previous prefix sum that, when subtracted from the current sum, equals `K`. If such a prefix sum exists, it means there is a valid run of stops that sums to `K`.
   - The count of such valid runs is accumulated in the `count` variable.

3. **Output**: Finally, the result is printed, which is the total number of ways the inspector can pick the runs that sum to exactly `K`.

### Complexity:
- The time complexity of this solution is O(n), which is efficient given the constraints (up to 200,000 stops).
- The space complexity is also O(n) in the worst case due to the storage of prefix sums in the dictionary.