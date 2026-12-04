To solve the problem of finding the largest number of checkpoints that a climber can choose such that each chosen checkpoint is strictly higher than the previous one, we can utilize a greedy algorithm approach. The idea is to iterate through the list of heights and keep track of the last chosen height. Whenever we find a height that is greater than the last chosen height, we select it and update our last chosen height.

Here's a complete Python program that implements this logic:

```python
def longest_increasing_subsequence(n, heights):
    if n == 0:
        return 0
    
    # Initialize the count of chosen checkpoints
    count = 0
    last_height = -1  # Start with a height that is lower than any possible height
    
    for height in heights:
        if height > last_height:
            count += 1
            last_height = height  # Update the last chosen height
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    heights = list(map(int, data[1].split()))
    
    result = longest_increasing_subsequence(n, heights)
    print(result)
```

### Explanation of the Code:

1. **Function Definition**: We define a function `longest_increasing_subsequence(n, heights)` that takes the number of checkpoints and a list of heights.

2. **Initialization**: We initialize `count` to keep track of the number of checkpoints chosen and `last_height` to a value lower than the minimum possible height (which is 1).

3. **Iterate Through Heights**: We loop through each height in the list:
   - If the current height is greater than `last_height`, we increment our `count` and update `last_height` to the current height.

4. **Input Handling**: In the `if __name__ == "__main__":` block, we read the input from standard input, split it into lines, and parse the number of checkpoints and their respective heights.

5. **Output**: Finally, we call the function and print the result.

### Complexity:
- The time complexity of this solution is O(n), where n is the number of checkpoints, since we are making a single pass through the list of heights.
- The space complexity is O(1) since we are only using a few extra variables for counting and tracking the last height.

This solution efficiently finds the largest number of checkpoints that can be chosen under the given constraints.