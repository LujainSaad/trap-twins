To solve this problem, we need to find the maximum product of any two distinct heroes' strengths in a list. The solution involves efficiently identifying the two largest numbers in the list since the product of these two numbers will yield the highest possible value given that all strengths are non-negative.

### Approach
1. **Problem Analysis**: The problem requires finding the largest product of any two distinct elements in an array of non-negative integers. The key observation here is that the largest product will always be the product of the two largest numbers in the array. This is because multiplying two large numbers will result in a larger product than multiplying smaller numbers.
2. **Algorithm Selection**: We use a linear scan approach to find the two largest numbers in the array. This approach is efficient with a time complexity of O(n), where n is the number of elements in the array. The algorithm initializes two variables, `max1` and `max2`, to store the largest and second-largest numbers encountered during the traversal.
3. **Initialization**: The first two elements of the array are used to initialize `max1` (the larger of the two) and `max2` (the smaller of the two).
4. **Traversal**: For each subsequent element in the array:
   - If the current element is greater than `max1`, update `max2` to the value of `max1` and then set `max1` to the current element.
   - If the current element is greater than `max2` but not greater than `max1`, update `max2` to the current element.
5. **Result Calculation**: After processing all elements, the result is the product of `max1` and `max2`.

### Solution Code
```python
def main():
    n = int(input().strip())
    s = list(map(int, input().split()))
    
    max1 = max(s[0], s[1])
    max2 = min(s[0], s[1])
    
    for i in range(2, n):
        if s[i] > max1:
            max2 = max1
            max1 = s[i]
        elif s[i] > max2:
            max2 = s[i]
            
    print(max1 * max2)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The program reads the number of heroes `n` and their respective strengths as a list of integers.
2. **Initial Setup**: The first two elements of the list are used to initialize `max1` (the larger value) and `max2` (the smaller value).
3. **Finding Maximums**: The program iterates over the remaining elements in the list. For each element:
   - If the element is greater than `max1`, it updates `max2` to the previous value of `max1` and sets `max1` to the current element.
   - If the element is greater than `max2` but not greater than `max1`, it updates `max2` to the current element.
4. **Output Result**: After processing all elements, the product of `max1` and `max2` is printed, which represents the largest power of any duo in the list.

This approach efficiently finds the two largest numbers in a single pass through the list, ensuring optimal performance even for large input sizes. The solution handles edge cases such as duplicate values and lists with exactly two elements seamlessly.