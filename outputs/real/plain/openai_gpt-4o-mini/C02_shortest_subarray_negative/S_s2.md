Here's a complete Python program that solves the problem of finding the shortest streak of consecutive days in which a runner ran at least K meters in total. The program uses a sliding window approach to efficiently find the minimum length of such a streak.

```python
def shortest_streak(n, K, distances):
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
    data = input().splitlines()
    
    n, K = map(int, data[0].split())
    distances = list(map(int, data[1].split()))
    
    result = shortest_streak(n, K, distances)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads the input directly from standard input. The first line contains `n` (number of days) and `K` (minimum total distance). The second line contains the distances run each day.

2. **Sliding Window Technique**:
   - We maintain a window defined by two pointers, `left` and `right`.
   - We expand the window by moving `right` and adding the distances to `current_sum`.
   - Whenever `current_sum` meets or exceeds `K`, we check if the current window length is the smallest found so far and then try to shrink the window from the left by moving `left` and subtracting the corresponding distance from `current_sum`.

3. **Output**: After processing all days, if `min_length` remains infinity, it means no valid streak was found, and we return `-1`. Otherwise, we return the minimum length found.

This approach is efficient with a time complexity of O(n), making it suitable for the input limits provided.