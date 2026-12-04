To solve this problem, we need to find the maximum product of two distinct elements from a given list of non-negative integers. The solution involves efficiently identifying the two largest numbers in the list, as their product will yield the maximum possible result given the constraints.

### Approach
1. **Problem Analysis**: The problem requires selecting two distinct elements from a list such that their product is maximized. Given that all elements are non-negative, the largest product will always be the product of the two largest numbers in the list. This is because multiplying two large numbers (whether they are the same or different) will result in the highest possible product compared to any other pair.
2. **Intuition**: The key insight here is that sorting the entire list would allow us to easily access the two largest elements. However, sorting has a time complexity of \(O(n \log n)\), which is acceptable for \(n\) up to \(2 \cdot 10^5\). Alternatively, we can traverse the list once to find the two largest elements in \(O(n)\) time, which is more efficient.
3. **Algorithm Selection**: We choose the single-pass approach to find the two largest elements. Initialize two variables, `first_max` and `second_max`, to keep track of the largest and second-largest elements encountered during the traversal. For each element in the list:
   - If the current element is greater than `first_max`, update `second_max` to the old value of `first_max` and set `first_max` to the current element.
   - Otherwise, if the current element is greater than `second_max`, update `second_max` to the current element.
4. **Complexity Analysis**: The algorithm runs in \(O(n)\) time since it processes each element exactly once. The space complexity is \(O(1)\) as we only use a few extra variables for tracking.

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    first_max = -1
    second_max = -1
    
    for num in arr:
        if num > first_max:
            second_max = first_max
            first_max = num
        elif num > second_max:
            second_max = num
            
    print(first_max * second_max)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line reads the integer `n` (the number of elements), and the second line reads the list of `n` integers.
2. **Initialization**: Two variables, `first_max` and `second_max`, are initialized to `-1` to start tracking the largest and second-largest numbers.
3. **Traversal**: The loop iterates through each number in the list:
   - If the current number is greater than `first_max`, `second_max` is updated to the previous value of `first_max`, and `first_max` is updated to the current number.
   - If the current number is not greater than `first_max` but is greater than `second_max`, `second_max` is updated to the current number.
4. **Output**: After processing all elements, the product of `first_max` and `second_max` is printed, which is the maximum product of any two distinct elements in the list.

This approach efficiently finds the solution in linear time with constant space, making it optimal for large input sizes.