To solve this problem, we need to maximize the total beauty points a gardener can achieve by planting flowers in pots such that no two adjacent pots are planted. The solution involves using dynamic programming to efficiently compute the maximum beauty by considering whether to plant in the current pot or skip it.

### Approach
1. **Problem Analysis**: The problem is analogous to the classic "House Robber" problem where we need to select non-adjacent elements from an array to maximize the sum. The constraints specify that the number of pots can be as large as 200,000, so an efficient O(n) solution is required.
2. **Dynamic Programming Setup**: We use two variables to keep track of the maximum beauty achievable up to the previous pot (`one_back`) and the pot before that (`two_back`). This avoids the need for a full DP array, optimizing space complexity to O(1).
3. **Base Cases Handling**:
   - If there is only one pot, the maximum beauty is simply the value of that pot.
   - If there are two pots, the maximum beauty is the larger value between the two pots since they cannot both be planted.
4. **Iterative Calculation**: For each subsequent pot (from the third pot onwards), the maximum beauty is computed as the maximum of:
   - The beauty achieved by skipping the current pot (i.e., the value from the previous pot, `one_back`).
   - The beauty achieved by planting in the current pot plus the beauty from two pots back (`two_back + current_pot_value`).
5. **Result Extraction**: After processing all pots, the value stored in `one_back` will be the maximum achievable beauty.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    b = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(b[0])
    else:
        two_back = b[0]
        one_back = max(b[0], b[1])
        for i in range(2, n):
            current = max(one_back, two_back + b[i])
            two_back = one_back
            one_back = current
        print(one_back)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first value is the number of pots `n`, followed by the list of beauty values `b`.
2. **Base Cases**:
   - For a single pot (`n == 1`), the solution is straightforward: the beauty value of the only pot.
   - For two pots (`n == 2`), the solution is the maximum of the two beauty values since they cannot both be chosen.
3. **Dynamic Programming Loop**:
   - Initialize `two_back` with the beauty of the first pot and `one_back` with the maximum beauty of the first two pots.
   - For each subsequent pot (from index 2 onwards), compute the current maximum beauty as the maximum of:
     - The beauty achieved by not planting in the current pot (`one_back`).
     - The beauty achieved by planting in the current pot plus the beauty from two pots back (`two_back + b[i]`).
   - Update `two_back` and `one_back` for the next iteration.
4. **Output Result**: After processing all pots, the value in `one_back` is printed, representing the maximum achievable beauty.

This approach efficiently computes the solution in O(n) time with O(1) additional space, making it suitable for large input sizes.