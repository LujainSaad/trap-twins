To solve this problem, we need to find the largest power of a duo, which is defined as the product of the strengths of two distinct heroes. Given that all strengths are non-negative integers, the solution involves identifying the two largest strengths in the list and computing their product.

### Approach
1. **Problem Analysis**: The problem requires finding the maximum product of any two distinct elements in an array of non-negative integers. The solution leverages the fact that the largest product will always come from the two largest numbers in the array.
2. **Intuition**: Since all numbers are non-negative, the two largest numbers will yield the highest product. This avoids the complexity of handling negative numbers, which could potentially result in a positive product (e.g., two negative numbers multiplying to a positive).
3. **Algorithm Selection**: Instead of sorting the entire array (which would take O(n log n) time), we can efficiently find the two largest numbers in a single pass through the array. This approach runs in O(n) time, which is optimal for large inputs (up to 200,000 elements).
4. **Optimization**: By maintaining two variables (`max1` and `max2`) to track the largest and second-largest numbers encountered during the traversal, we ensure that we only need one pass through the array. This method is both time and space efficient.

### Solution Code
```python
def main():
    n = int(input().strip())
    strengths = list(map(int, input().split()))
    
    max1 = -1
    max2 = -1
    
    for num in strengths:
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
1. **Reading Input**: The program starts by reading the number of heroes `n` and their respective strengths from standard input.
2. **Initialization**: Two variables, `max1` and `max2`, are initialized to -1 to keep track of the largest and second-largest strengths encountered.
3. **Traversal**: The program iterates through each strength in the list. For each number:
   - If the current number is greater than `max1`, it updates `max2` to the previous value of `max1` and sets `max1` to the current number.
   - If the current number is greater than `max2` but not greater than `max1`, it updates `max2` to the current number.
4. **Output**: After processing all elements, the product of `max1` and `max2` is printed, which represents the largest power of any duo in the list.

This approach efficiently finds the solution in linear time with constant space complexity, making it suitable for large input sizes as specified in the problem constraints.