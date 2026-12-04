Here's a complete Python program that solves the "Lucky Stretch" problem using Kadane's algorithm. This algorithm efficiently finds the maximum sum of a contiguous subarray in linear time.

```python
def max_lucky_stretch(n, tiles):
    max_sum = float('-inf')
    current_sum = 0
    
    for number in tiles:
        current_sum += number
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
            
    return max_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    tiles = list(map(int, data[1].split()))
    
    result = max_lucky_stretch(n, tiles)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of tiles `n`, and the second line contains the tile values.
2. **Kadane's Algorithm**:
   - We initialize `max_sum` to negative infinity to ensure that any sum we calculate will be larger.
   - We maintain a `current_sum` that tracks the sum of the current stretch of tiles.
   - As we iterate through each tile:
     - We add the tile's value to `current_sum`.
     - If `current_sum` exceeds `max_sum`, we update `max_sum`.
     - If `current_sum` drops below zero, we reset it to zero because starting a new stretch from the next tile could yield a higher sum.
3. **Output**: Finally, we print the maximum sum found.

This solution runs in O(n) time, making it efficient for the input constraints provided.