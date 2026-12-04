To solve this problem, we need to find the largest power of a duo, which is defined as the product of the strengths of two different heroes. Given that all strengths are non-negative integers, the largest product will be the product of the two largest strengths in the list.

### Approach
1. **Problem Analysis**: The problem requires us to compute the maximum product of any two distinct elements in a list of non-negative integers. The solution involves identifying the two largest numbers in the list since their product will be the largest possible product among all pairs.
2. **Intuition**: Since all numbers are non-negative, the largest product will always be the product of the two largest numbers. For example, in the list [5, 4, 1, 3], the two largest numbers are 5 and 4, and their product is 20.
3. **Algorithm Selection**: Instead of sorting the entire list (which would take O(n log n) time), we can efficiently find the two largest numbers in a single pass through the list. This approach runs in O(n) time, which is optimal for large lists (up to 200,000 elements).
4. **Optimization**: By maintaining two variables to track the largest and second-largest numbers as we iterate through the list, we avoid the overhead of sorting and directly compute the result in linear time.

### Solution Code
```python
def main():
    n = int(input().strip())
    strengths = list(map(int, input().split()))
    
    max1 = 0
    max2 = 0
    
    for s in strengths:
        if s > max1:
            max2 = max1
            max1 = s
        elif s > max2:
            max2 = s
            
    print(max1 * max2)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input is the number of heroes, `n`. The second line contains the strengths of the heroes as a list of integers.
2. **Initialization**: Two variables, `max1` and `max2`, are initialized to zero. These will store the largest and second-largest strengths encountered during the iteration.
3. **Iterating Through Strengths**: For each strength in the list:
   - If the current strength is greater than `max1`, update `max2` to the previous value of `max1` and set `max1` to the current strength.
   - If the current strength is greater than `max2` but not greater than `max1`, update `max2` to the current strength.
4. **Output Result**: After processing all strengths, the product of `max1` and `max2` is printed, which is the largest possible power of any duo.

This approach efficiently finds the two largest numbers in a single pass, ensuring optimal performance even for large input sizes. The solution handles edge cases such as all zeros or duplicate maximum values correctly.