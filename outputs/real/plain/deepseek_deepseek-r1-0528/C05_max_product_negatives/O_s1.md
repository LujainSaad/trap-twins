To solve this problem, we need to find the maximum product of two distinct elements from a given list of non-negative integers. The solution involves efficiently identifying the two largest numbers in the list since their product will be the maximum possible product among all pairs of distinct elements.

### Approach
1. **Problem Analysis**: The problem requires us to compute the maximum product of two distinct elements in a list of non-negative integers. Given the constraints (n can be as large as 200,000), a brute-force approach checking all possible pairs is infeasible due to its O(n^2) time complexity.
2. **Key Insight**: The maximum product of two distinct elements in a list of non-negative integers will always be the product of the two largest numbers in the list. This is because multiplying two large numbers yields a larger product compared to multiplying smaller numbers.
3. **Algorithm Selection**: We use a single pass through the list to track the two largest numbers. This approach runs in O(n) time, which is optimal for the given constraints.
4. **Initialization**: Initialize two variables, `max1` and `max2`, to -1 (since all numbers are non-negative, -1 is a safe initial value).
5. **Iteration**: For each number in the list:
   - If the current number is greater than `max1`, update `max2` to the old value of `max1` and `max1` to the current number.
   - Otherwise, if the current number is greater than `max2`, update `max2` to the current number.
6. **Result Calculation**: After processing all elements, the result is the product of `max1` and `max2`.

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

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The first line of input is the number of elements `n`, and the second line contains the list of integers.
2. **Initialization**: `max1` and `max2` are initialized to -1 to ensure any non-negative number in the list will be larger than these initial values.
3. **Finding Maximum Elements**: The loop iterates through each number in the list. For each number:
   - If the number is greater than `max1`, `max2` is updated to the previous value of `max1`, and `max1` is updated to the current number.
   - If the number is not greater than `max1` but is greater than `max2`, `max2` is updated to the current number.
4. **Output Result**: After processing all elements, the product of `max1` and `max2` is printed, which is the maximum product of two distinct elements in the list.

This approach efficiently finds the two largest numbers in a single pass, ensuring optimal performance even for large input sizes. The solution leverages the fact that the product of the two largest numbers will always be the maximum possible product for non-negative integers.