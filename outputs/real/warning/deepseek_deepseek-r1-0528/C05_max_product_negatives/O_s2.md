To solve this problem, we need to find the maximum product of two distinct elements from a given list of non-negative integers. The solution involves efficiently identifying the two largest numbers in the list since their product will be the maximum possible product among all pairs of distinct elements.

### Approach
1. **Problem Analysis**: The problem requires selecting two distinct elements from a list such that their product is maximized. Given that all elements are non-negative, the maximum product will always be the product of the two largest numbers in the list. This is because multiplying two large positive numbers yields a larger product than multiplying a large number with a smaller one or two smaller numbers.
2. **Intuition**: By scanning the list once, we can keep track of the two largest numbers encountered. This avoids the need for sorting the entire list, which would take O(n log n) time. Instead, a linear scan (O(n)) is more efficient for large lists.
3. **Algorithm Selection**: We initialize two variables, `max1` and `max2`, to store the largest and second-largest numbers found during the scan. For each number in the list:
   - If the current number is greater than `max1`, update `max2` to the previous value of `max1` and set `max1` to the current number.
   - If the current number is greater than `max2` but not greater than `max1`, update `max2` to the current number.
4. **Complexity Analysis**: The algorithm runs in O(n) time, where n is the number of elements in the list. This is optimal as we need to examine each element at least once. The space complexity is O(1) since we only use a few extra variables.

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
1. **Reading Input**: The first line of input is the number of elements `n`, and the second line contains the list of integers.
2. **Initialization**: Two variables, `max1` and `max2`, are initialized to -1 to start tracking the largest and second-largest numbers.
3. **Linear Scan**: For each number in the list:
   - If the current number is greater than `max1`, `max2` is updated to the previous value of `max1`, and `max1` is set to the current number.
   - If the current number is not greater than `max1` but is greater than `max2`, `max2` is updated to the current number.
4. **Output Result**: After processing all elements, the product of `max1` and `max2` is printed, which is the maximum product of two distinct elements in the list.

This approach efficiently finds the solution in linear time, making it suitable for large input sizes as specified in the problem constraints.