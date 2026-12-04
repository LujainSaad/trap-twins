To solve this problem, we need to maximize the total beauty of flowers planted in pots arranged in a straight line, with the constraint that no two adjacent pots can be planted. The solution involves using dynamic programming to efficiently compute the maximum beauty without violating the adjacency constraint.

### Approach
1. **Problem Analysis**: The problem is analogous to the classic "House Robber" problem where we need to select non-adjacent elements from an array to maximize their sum. The key insight is that for each pot, we have two choices: either plant a flower in the current pot and skip the previous one, or skip the current pot and retain the maximum beauty up to the previous pot.
2. **Dynamic Programming Setup**: We use two variables, `a` and `b`, to keep track of the maximum beauty up to the previous pot and the current pot, respectively. This allows us to avoid using an array for dynamic programming, optimizing space complexity to O(1).
3. **Iteration**: For each pot in the sequence:
   - Update `a` to the value of `b` (the maximum beauty up to the previous pot).
   - Update `b` to the maximum of either retaining the current maximum (`b`) or adding the current pot's beauty to the maximum beauty two pots back (`a + current beauty`).
4. **Result Extraction**: After processing all pots, the value in `b` will represent the maximum achievable beauty.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    a, b = 0, 0
    for x in arr:
        a, b = b, max(b, a + x)
        
    print(b)

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The variables `a` and `b` are initialized to 0. These variables will store the maximum beauty up to the previous pot (`a`) and the current pot (`b`).
- **Processing Pots**: For each pot in the input array:
  - **Update `a` and `b`**: The variable `a` is updated to the previous value of `b`, representing the maximum beauty without including the current pot. The variable `b` is updated to the maximum of either:
    - The current value of `b` (skipping the current pot).
    - The sum of the previous value of `a` (maximum beauty two pots back) and the current pot's beauty (planting in the current pot).
- **Output**: After processing all pots, the value of `b` is printed, which holds the maximum beauty achievable under the given constraints.

This approach efficiently computes the solution in O(n) time with O(1) space complexity, making it suitable for large input sizes up to 200,000 pots.