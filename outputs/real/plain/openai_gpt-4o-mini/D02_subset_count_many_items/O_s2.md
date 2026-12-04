Here's a complete Python program that solves the problem of counting the subsets of indices whose elements add up to exactly a given target sum \( S \). The program uses a recursive approach to explore all possible subsets of the input integers.

```python
def count_subsets(nums, target, index, memo):
    # Base case: if target is 0, we found a valid subset
    if target == 0:
        return 1
    # If we have gone through all numbers or target becomes negative
    if index >= len(nums) or target < 0:
        return 0
    # Check if we have already computed this state
    if (index, target) in memo:
        return memo[(index, target)]
    
    # Count subsets including the current number and excluding it
    include_current = count_subsets(nums, target - nums[index], index + 1, memo)
    exclude_current = count_subsets(nums, target, index + 1, memo)
    
    # Store the result in the memo dictionary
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
    
    # Define the modulo constant
    MOD = 10**9 + 7
    
    # Use a memoization dictionary to store results of subproblems
    memo = {}
    
    # Count the subsets that sum to S
    result = count_subsets(nums, S, 0, memo)
    
    # Print the result
    print(result)
```

### Explanation of the Code:
1. **Function Definition**: The function `count_subsets` is defined to recursively count the number of subsets that sum to a given target. It takes the list of numbers, the current target, the current index in the list, and a memoization dictionary to store previously computed results.

2. **Base Cases**:
   - If the target is zero, it means we found a valid subset, so we return 1.
   - If the index exceeds the length of the list or the target becomes negative, we return 0 as no valid subset can be formed.

3. **Memoization**: Before computing the result for the current state, we check if it has already been computed and stored in the `memo` dictionary.

4. **Recursive Calls**: The function makes two recursive calls:
   - One including the current number (subtracting its value from the target).
   - One excluding the current number.

5. **Combining Results**: The results from including and excluding the current number are combined and stored in the memoization dictionary.

6. **Main Block**: The main block reads input, initializes the memoization dictionary, and calls the counting function. Finally, it prints the result.

### Input/Output:
- The program reads from standard input and expects the first line to contain \( n \) and \( S \), followed by a line of integers.
- It outputs the count of subsets that sum to \( S \) modulo \( 10^9 + 7 \). 

This approach efficiently handles the constraints provided, especially since \( n \) is small (up to 20), allowing us to explore all subsets using recursion.