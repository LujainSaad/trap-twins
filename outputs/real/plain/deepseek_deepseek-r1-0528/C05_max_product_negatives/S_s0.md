To solve this problem, we need to find the largest power of a duo formed by two different heroes, where the power is defined as the product of their strengths. Given that all strengths are non-negative integers, the solution involves identifying the two largest strengths in the list and computing their product.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum product of any two distinct elements in a list of non-negative integers. The constraints specify that the list size can be as large as 200,000, so an efficient solution is necessary.
2. **Intuition**: The largest product of any two numbers in a list of non-negative integers will always be the product of the two largest numbers. This is because multiplying two large numbers yields a larger result compared to multiplying any other pair of numbers.
3. **Algorithm Selection**: Instead of sorting the entire list (which would take O(n log n) time), we can traverse the list once to find the two largest numbers in O(n) time. This approach is more efficient for large input sizes.
4. **Optimization**: Initialize two variables, `max1` and `max2`, to keep track of the largest and second-largest numbers encountered during the traversal. For each number in the list, update these variables accordingly:
   - If the current number is greater than `max1`, update `max2` to the previous value of `max1` and set `max1` to the current number.
   - If the current number is between `max1` and `max2`, update `max2` to the current number.
5. **Result Calculation**: After processing all elements, the result is the product of `max1` and `max2`.

### Solution Code
```python
n = int(input().strip())
arr = list(map(int, input().split()))

max1 = -1
max2 = -1

for num in arr:
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2:
        max2 = num

print(max1 * max2)
```

### Explanation
1. **Reading Input**: The first line reads the integer `n`, the number of heroes. The second line reads the list of strengths.
2. **Initialization**: Two variables, `max1` and `max2`, are initialized to -1 to keep track of the largest and second-largest strengths. Since all strengths are non-negative, these initial values will be updated during the traversal.
3. **Traversal**: For each strength in the list:
   - If the current strength is greater than `max1`, `max2` is updated to the previous value of `max1`, and `max1` is updated to the current strength.
   - If the current strength is greater than `max2` but not greater than `max1`, `max2` is updated to the current strength.
4. **Output**: The product of `max1` and `max2` is printed, which represents the largest power of any duo in the list.

This approach efficiently finds the two largest numbers in a single pass through the list, ensuring optimal performance even for large input sizes. The solution leverages the fact that the product of the two largest numbers will always be the maximum possible product for non-negative integers.