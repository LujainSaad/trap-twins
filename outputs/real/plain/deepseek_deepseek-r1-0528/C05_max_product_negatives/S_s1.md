To solve this problem, we need to find the maximum product of any two distinct heroes' strengths in a given list. The solution involves efficiently identifying the two largest numbers in the list since their product will be the largest possible, given that all strengths are non-negative.

### Approach
1. **Problem Analysis**: The problem requires us to compute the largest product of any two distinct heroes' strengths. Since all strengths are non-negative, the largest product will always be the product of the two largest numbers in the list.
2. **Intuition**: By scanning through the list once, we can keep track of the two largest numbers encountered. This avoids the need for sorting the entire list, which would be less efficient for large inputs.
3. **Algorithm Selection**: We use a single-pass approach to traverse the list. For each number, we compare it with the current largest and second-largest numbers. If the number is larger than the current largest, we update both the largest and second-largest. If it is only larger than the second-largest, we update the second-largest.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of heroes. This is optimal because we need to examine each hero's strength at least once. The space complexity is O(1) since we only store two additional variables.

### Solution Code
```python
def main():
    n = int(input().strip())
    strengths = list(map(int, input().split()))
    
    first_max = 0
    second_max = 0
    
    for num in strengths:
        if num > first_max:
            second_max = first_max
            first_max = num
        elif num > second_max:
            second_max = num
            
    result = first_max * second_max
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input is the number of heroes, `n`. The second line contains the strengths of the heroes as a list of integers.
2. **Initialization**: We initialize two variables, `first_max` and `second_max`, to zero. These will hold the two largest strengths encountered during the traversal.
3. **Traversal**: For each strength in the list:
   - If the current strength is greater than `first_max`, we update `second_max` to the old value of `first_max` and set `first_max` to the current strength.
   - If the current strength is only greater than `second_max` (but not `first_max`), we update `second_max` to the current strength.
4. **Result Calculation**: After processing all strengths, the product of `first_max` and `second_max` gives the largest possible power of any duo, which is printed as the result.

This approach efficiently finds the solution in linear time with constant space, making it suitable for large input sizes as specified in the problem constraints.