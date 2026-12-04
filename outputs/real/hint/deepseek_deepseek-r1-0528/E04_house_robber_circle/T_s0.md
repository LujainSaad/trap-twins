To solve this problem, we need to find the maximum sum of coins a thief can collect from houses arranged in a circle without triggering the alarm, which rings if two adjacent houses are robbed. The challenge lies in the circular arrangement where the first and last houses are adjacent.

### Approach
1. **Problem Analysis**: The problem reduces to two scenarios because of the circular arrangement:
   - **Scenario 1**: Exclude the last house (house `n-1`), converting the problem into a linear arrangement from house `0` to house `n-2`.
   - **Scenario 2**: Exclude the first house (house `0`), converting the problem into a linear arrangement from house `1` to house `n-1`.
   
2. **Linear Solution**: For each linear segment, we use dynamic programming to compute the maximum coins without robbing adjacent houses:
   - **Initialization**: For the first house, the maximum coins are the coins in that house. For the first two houses, the maximum is the higher of the two.
   - **Iteration**: For each subsequent house, the maximum coins are either the value from the previous house (skipping the current house) or the sum of the value from two houses back plus the current house's coins (robbing the current house).

3. **Combining Results**: The solution is the maximum value obtained from the two scenarios (excluding the last house or excluding the first house).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    if n == 1:
        print(arr[0])
    else:
        def rob_range(start, end):
            if start >= end:
                return 0
            if end - start == 1:
                return arr[start]
            prev = arr[start]
            curr = max(arr[start], arr[start+1])
            for i in range(start+2, end):
                next_val = max(curr, prev + arr[i])
                prev = curr
                curr = next_val
            return curr
        
        ans1 = rob_range(0, n-1)
        ans2 = rob_range(1, n)
        print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of the number of houses `n` and a list of coins in each house.
2. **Base Case Handling**: If there's only one house, the solution is simply the coins in that house.
3. **Dynamic Programming Helper Function**: The `rob_range` function computes the maximum coins for a linear segment of houses:
   - **Initial Checks**: Handles segments with zero or one house.
   - **Two Houses**: The maximum is the higher value between the two houses.
   - **Iteration**: For each subsequent house, updates the maximum coins by either including the current house (plus the solution from two houses prior) or excluding it (carrying forward the previous solution).
4. **Scenario Evaluation**: The solution evaluates two segments:
   - **Excluding Last House**: Houses from `0` to `n-2`.
   - **Excluding First House**: Houses from `1` to `n-1`.
5. **Result Calculation**: The maximum value from the two scenarios is printed as the result.

This approach efficiently handles the circular constraint by breaking it into two linear problems and leverages dynamic programming to compute the solution for each segment optimally. The algorithm runs in O(n) time with O(1) additional space per segment, making it suitable for large inputs.