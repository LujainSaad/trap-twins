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
1. **Function Definition**: The function `max_lucky_stretch` takes two parameters: `n` (the number of tiles) and `tiles` (the list of integers on the tiles).
2. **Initialization**: We initialize `max_sum` to negative infinity to ensure any sum will be larger, and `current_sum` to zero to start summing from the beginning.
3. **Iterate through Tiles**: We loop through each number in the `tiles` list:
   - Add the current number to `current_sum`.
   - If `current_sum` exceeds `max_sum`, we update `max_sum`.
   - If `current_sum` drops below zero, we reset it to zero since a negative sum would not contribute positively to any future sums.
4. **Input Handling**: The program reads input from standard input, splits it into lines, and processes the first line as the number of tiles and the second line as the list of tile values.
5. **Output**: Finally, it prints the maximum sum found.

### Complexity:
- **Time Complexity**: O(n), where n is the number of tiles, since we only make a single pass through the list.
- **Space Complexity**: O(1), as we are using a constant amount of space regardless of the input size. 

This program efficiently computes the maximum sum of a contiguous subarray and handles the constraints provided in the problem statement.