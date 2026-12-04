Here's a complete Python program that solves the problem of finding the shortest streak of consecutive days in which a runner ran at least K meters in total. The program uses a sliding window approach to efficiently find the minimum length of such a streak.

```python
def find_min_streak(n, K, distances):
    left = 0
    current_sum = 0
    min_length = float('inf')
    
    for right in range(n):
        current_sum += distances[right]
        
        while current_sum >= K:
            min_length = min(min_length, right - left + 1)
            current_sum -= distances[left]
            left += 1
            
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

1. **Function Definition**: The function `find_min_streak` takes three parameters: `n` (number of days), `K` (minimum total distance), and `distances` (list of distances run each day).

2. **Sliding Window Technique**:
   - We maintain a window defined by two pointers: `left` and `right`.
   - We iterate through the list with the `right` pointer, adding the distance of the current day to `current_sum`.
   - Whenever `current_sum` is greater than or equal to `K`, we check if the current window length (`right - left + 1`) is the smallest found so far and update `min_length` if it is.
   - We then increment the `left` pointer to try and reduce the window size while still maintaining the condition that `current_sum` is at least `K`.

3. **Final Result**: After processing all days, if `min_length` remains as `float('inf')`, it means no valid streak was found, and we return `-1`. Otherwise, we return the minimum length found.

4. **Input Handling**: The program reads from standard input, splits the input into manageable parts, and converts them into the required types.

### Complexity:
- The time complexity of this solution is O(n) since each element is processed at most twice (once by the `right` pointer and once by the `left` pointer).
- The space complexity is O(1) if we disregard the input storage, as we only use a few additional variables.