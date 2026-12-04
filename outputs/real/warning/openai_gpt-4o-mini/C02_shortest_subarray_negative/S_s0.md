To solve the problem of finding the shortest streak of consecutive days where the total distance run is at least \( K \), we can utilize the sliding window (or two-pointer) technique. This approach allows us to efficiently explore the array of distances while maintaining a running sum of the distances within a current window.

Here's a step-by-step breakdown of the solution:

1. **Initialize Variables**: We need a variable to keep track of the current sum of distances, pointers for the start and end of our window, and a variable to store the minimum length of the valid streak.

2. **Expand the Window**: We will iterate through the array using an end pointer to expand our window by adding the current day's distance to the current sum.

3. **Contract the Window**: Whenever the current sum meets or exceeds \( K \), we will try to shrink the window from the start by moving the start pointer to the right, while updating the minimum length of the streak.

4. **Check for Valid Streak**: If we find a valid streak (where the sum is at least \( K \)), we update our minimum length. If we finish iterating through the array and never found a valid streak, we return -1.

5. **Output the Result**: Finally, we print the minimum length found or -1 if no valid streak exists.

Here's the complete Python program implementing the above logic:

```python
def find_min_streak(n, K, distances):
    min_length = float('inf')
    current_sum = 0
    start = 0
    
    for end in range(n):
        current_sum += distances[end]
        
        while current_sum >= K:
            min_length = min(min_length, end - start + 1)
            current_sum -= distances[start]
            start += 1
    
    return min_length if min_length != float('inf') else -1

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    distances = list(map(int, data[2:n+2]))
    
    result = find_min_streak(n, K, distances)
    print(result)
```

### Explanation of the Code:
- We define a function `find_min_streak` that takes the number of days \( n \), the target distance \( K \), and the list of distances.
- We maintain a `current_sum` to keep track of the total distance in the current window and a `start` pointer to denote the beginning of the window.
- The outer loop iterates through each day (using the `end` pointer), and the inner loop checks if the current sum is sufficient to meet or exceed \( K \). If it is, we attempt to shrink the window from the left.
- Finally, we check if we found any valid streak and return the appropriate result.

This solution is efficient with a time complexity of \( O(n) \), making it suitable for the input limits provided.