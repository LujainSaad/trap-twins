This problem is a classic maximum product of two elements in an array. The solution efficiently finds the two numbers (at distinct positions) that yield the maximum product by considering both the two largest numbers (which could produce a large positive product) and the two smallest numbers (whose product is positive when both are negative). 

### Approach
1. **Initialization**: Start by initializing variables to track the two largest (`max1`, `max2`) and two smallest (`min1`, `min2`) numbers using the first two elements of the array.
2. **Iteration**: For each subsequent element in the array:
   - **Update Maximums**: If the current number is greater than `max1`, shift `max1` to `max2` and set `max1` to the current number. If it is only greater than `max2`, update `max2` to the current number.
   - **Update Minimums**: If the current number is smaller than `min1`, shift `min1` to `min2` and set `min1` to the current number. If it is only smaller than `min2`, update `min2` to the current number.
3. **Result Calculation**: After processing all elements, compute the products of the two largest numbers (`max1 * max2`) and the two smallest numbers (`min1 * min2`). The result is the maximum of these two products.

### Solution Code
```python
n = int(input().strip())
arr = list(map(int, input().split()))

max1 = max(arr[0], arr[1])
max2 = min(arr[0], arr[1])
min1 = min(arr[0], arr[1])
min2 = max(arr[0], arr[1])

for i in range(2, n):
    num = arr[i]
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2:
        max2 = num
        
    if num < min1:
        min2 = min1
        min1 = num
    elif num < min2:
        min2 = num

print(max(max1 * max2, min1 * min2))
```

### Explanation
- **Initialization**: The first two elements of the array are used to initialize the largest (`max1`, `max2`) and smallest (`min1`, `min2`) values. `max1` is the larger of the first two, and `max2` is the smaller. Similarly, `min1` is the smaller, and `min2` is the larger of the first two.
- **Iteration**: For each subsequent element:
  - **Updating Maximums**: If the current element is larger than `max1`, `max2` is updated to the previous `max1`, and `max1` is set to the current element. If it is only larger than `max2`, `max2` is updated to the current element.
  - **Updating Minimums**: If the current element is smaller than `min1`, `min2` is updated to the previous `min1`, and `min1` is set to the current element. If it is only smaller than `min2`, `min2` is updated to the current element.
- **Result Calculation**: The maximum product is determined by comparing the product of the two largest numbers (`max1 * max2`) and the product of the two smallest numbers (`min1 * min2`). The larger of these two products is printed as the result.

This approach efficiently processes the array in linear time, making it optimal for large input sizes. The solution handles both positive and negative numbers correctly by considering the scenarios where the product of two negatives could yield a large positive result.