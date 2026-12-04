To solve this problem, we need to find the maximum product of two distinct elements from a given list of non-negative integers. The solution involves efficiently identifying the two largest numbers in the list since their product will be the maximum possible product of any two distinct elements.

### Approach
1. **Problem Analysis**: The problem requires us to compute the maximum product of two distinct elements from a list of non-negative integers. The key observation here is that the maximum product will always be the product of the two largest numbers in the list. This is because the product of two larger numbers will always be greater than or equal to the product of any other pair of numbers when all numbers are non-negative.
2. **Algorithm Selection**: Instead of sorting the entire list (which would take O(n log n) time), we can traverse the list once to find the two largest elements. This approach runs in O(n) time, which is optimal for large lists (up to 200,000 elements).
3. **Initialization**: Initialize two variables, `max1` and `max2`, to keep track of the largest and second-largest numbers encountered during the traversal. Start with `max1` and `max2` set to -1 (since all numbers are non-negative, this is safe).
4. **Traversal**: For each number in the list:
   - If the current number is greater than `max1`, update `max2` to the old value of `max1` and set `max1` to the current number.
   - If the current number is between `max1` and `max2`, update `max2` to the current number.
5. **Result Calculation**: After processing all elements, the result is the product of `max1` and `max2`.

### Solution Code
```python
def main():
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

if __name__ == "__main__":
    main()
```

### Explanation
- **Initialization**: The variables `max1` and `max2` are initialized to -1 to start tracking the largest and second-largest numbers.
- **Traversal**: The loop processes each number in the list:
  - If a number is larger than `max1`, it becomes the new `max1`, and the previous `max1` becomes `max2`.
  - If a number is not larger than `max1` but is larger than `max2`, it becomes the new `max2`.
- **Result Calculation**: After processing all numbers, the product of `max1` and `max2` is printed, which is the maximum product of any two distinct elements in the list.

This approach efficiently finds the solution in linear time, O(n), which is optimal for the given constraints. The space complexity is O(1) since only two additional variables are used.