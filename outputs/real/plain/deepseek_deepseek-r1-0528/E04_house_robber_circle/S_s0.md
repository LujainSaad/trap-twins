To solve this problem, we need to maximize the total beauty obtained by planting flowers in pots such that no two adjacent pots are planted. The solution involves using dynamic programming to efficiently compute the maximum beauty by considering whether to include the current pot or skip it based on the previous choices.

### Approach
1. **Problem Analysis**: The problem is a classic example of the "House Robber" problem, where we need to select a subset of non-adjacent elements from an array to maximize their sum. The constraints specify that the array can be as large as 200,000 elements, so an efficient O(n) solution is required.
2. **Dynamic Programming Setup**: We use two variables to keep track of the maximum beauty achievable up to the previous pot (`one_step`) and the pot before that (`two_steps`). This avoids the need for a full DP array, optimizing space complexity to O(1).
3. **Iteration**: For each pot starting from the second one, we compute the maximum beauty achievable by either:
   - Skipping the current pot, thus retaining the value from `one_step`.
   - Including the current pot, which adds its beauty to the value from `two_steps` (since we cannot include the adjacent pot).
4. **Update Variables**: After computing the current maximum, we update `two_steps` to the previous `one_step` and `one_step` to the current maximum before moving to the next pot.
5. **Edge Handling**: If there's only one pot, its beauty is directly the solution.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    if n == 1:
        print(arr[0])
    else:
        two_steps = 0
        one_step = arr[0]
        for i in range(1, n):
            current = max(one_step, two_steps + arr[i])
            two_steps = one_step
            one_step = current
            
        print(one_step)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the number of pots `n`, and the second line reads the beauty values for each pot into an array `arr`.
2. **Edge Case Handling**: If there's only one pot, the solution is simply the beauty of that pot.
3. **Dynamic Programming Initialization**: `two_steps` is initialized to 0 (representing no pots considered), and `one_step` is initialized to the beauty of the first pot.
4. **Iterating Through Pots**: For each subsequent pot (from index 1 to `n-1`):
   - **Compute Current Maximum**: The current maximum beauty is either the value from `one_step` (skipping the current pot) or `two_steps + arr[i]` (including the current pot).
   - **Update Variables**: `two_steps` is updated to the previous `one_step`, and `one_step` is updated to the current maximum.
5. **Output Result**: After processing all pots, `one_step` holds the maximum beauty achievable, which is printed as the result.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it suitable for large input sizes.