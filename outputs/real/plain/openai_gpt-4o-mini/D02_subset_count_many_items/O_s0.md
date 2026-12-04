Here's a complete Python program that solves the problem of counting the subsets of given integers that sum up to a specified target \( S \). The program uses a recursive approach to explore all possible subsets and counts those that meet the criteria. Given the constraints, this approach is feasible.

```python
def count_subsets(nums, target, index, memo):
    # Base case: if target is 0, we found a valid subset
    if target == 0:
        return 1
    # Base case: if we exceed the target or run out of numbers
    if target < 0 or index == len(nums):
        return 0
    
    # Check if the result is already computed
    if (index, target) in memo:
        return memo[(index, target)]
    
    # Count subsets including the current number and excluding it
    include_current = count_subsets(nums, target - nums[index], index + 1, memo)
    exclude_current = count_subsets(nums, target, index + 1, memo)
    
    # Store the result in memoization dictionary
    memo[(index, target)] = (include_current + exclude_current) % MOD
    return memo[(index, target)]

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and S
    n, S = map(int, data[0].split())
    # Read the array of integers
    nums = list(map(int, data[1].split()))
    
    MOD = 10**9 + 7
    memo = {}
    
    # Count the subsets that sum to S
    result = count_subsets(nums, S, 0, memo)
    
    # Print the result
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads the input directly from standard input. It expects the first line to contain two integers \( n \) and \( S \), and the second line to contain \( n \) integers.

2. **Recursive Function**: The `count_subsets` function is defined to recursively count the number of subsets that sum to the target:
   - If the target becomes zero, it means we found a valid subset, so it returns 1.
   - If the target goes negative or we run out of numbers, it returns 0.
   - The function uses memoization to store results of previously computed states to avoid redundant calculations.

3. **Counting Logic**: For each number, the function considers two scenarios:
   - Including the current number in the subset.
   - Excluding the current number from the subset.
   The results of these two scenarios are combined to get the total count.

4. **Output**: Finally, the result is printed, which is the count of subsets that sum to \( S \), modulo \( 10^9 + 7 \).

This program efficiently counts the valid subsets even for the upper limits of the input constraints.