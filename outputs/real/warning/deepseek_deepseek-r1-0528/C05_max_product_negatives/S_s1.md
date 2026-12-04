To solve this problem, we need to find the maximum power of a duo formed by two distinct heroes, where the power is defined as the product of their strengths. Given that all strengths are non-negative integers, the solution involves identifying the two largest numbers in the list of strengths and computing their product.

### Approach
1. **Problem Analysis**: The problem requires us to compute the maximum product of any two distinct elements in an array of non-negative integers. The key observation here is that the largest product will always be the product of the two largest numbers in the array. This is because multiplying two large numbers yields a larger result than multiplying a large number with a smaller one or two smaller numbers together.
2. **Algorithm Selection**: Instead of sorting the entire array (which would take O(n log n) time), we can efficiently find the two largest numbers in a single pass through the array. This approach runs in O(n) time, which is optimal for large input sizes (up to 200,000 elements).
3. **Optimization**: By traversing the array once, we maintain two variables, `max1` and `max2`, which track the largest and second-largest numbers encountered so far. For each element in the array, we update these variables if the current element is larger than either `max1` or `max2`.
4. **Edge Cases**: The solution handles edge cases such as all elements being zero (resulting in zero) or the two largest elements being the same (their product is still the maximum possible).

### Solution Code
```python
def main():
    n = int(input().strip())
    arr = list(map(int, input().split()))
    
    max1 = 0
    max2 = 0
    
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
1. **Reading Input**: The first line of input is the number of heroes, `n`, and the second line contains the strengths of the heroes as a list of integers.
2. **Initialization**: Two variables, `max1` and `max2`, are initialized to zero to keep track of the largest and second-largest strengths encountered.
3. **Traversing the Array**: For each strength in the list:
   - If the current strength is greater than `max1`, `max2` is updated to the previous value of `max1`, and `max1` is updated to the current strength.
   - If the current strength is greater than `max2` but not greater than `max1`, `max2` is updated to the current strength.
4. **Output Result**: After processing all elements, the product of `max1` and `max2` is printed, which represents the maximum power of any duo in the list.

This approach efficiently finds the two largest numbers in linear time, ensuring optimal performance even for large input sizes. The solution is straightforward and leverages simple comparisons to maintain the necessary state during traversal.