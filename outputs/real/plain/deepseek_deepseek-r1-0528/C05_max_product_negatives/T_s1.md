To solve this problem, we need to find the maximum product of two distinct integers from a given list. The solution involves efficiently determining the two numbers whose product is the largest possible among all possible pairs. 

### Approach
1. **Problem Analysis**: The challenge is to select two distinct integers from a list such that their product is maximized. The key observation here is that the maximum product can either be the product of the two largest numbers (if both are positive) or the product of the two smallest numbers (if both are negative). This is because multiplying two negative numbers results in a positive product, which could be larger than the product of two positive numbers if the negatives have larger absolute values.
2. **Intuition**: By sorting the list, we can easily access the two smallest and the two largest numbers. The maximum product will then be the larger of the products of these two pairs.
3. **Algorithm Selection**: 
   - **Sorting**: The list is sorted to bring the smallest numbers to the front and the largest numbers to the end.
   - **Comparison**: The product of the first two numbers (smallest) and the product of the last two numbers (largest) are computed. The maximum of these two products is the answer.
4. **Complexity Analysis**: Sorting the list takes \(O(n \log n)\) time, where \(n\) is the number of elements in the list. The subsequent operations (accessing elements and computing products) are constant time \(O(1)\). Thus, the overall complexity is dominated by the sorting step, which is efficient for the given constraints (\(n \leq 2 \cdot 10^5\)).

### Solution Code
```python
n = int(input().strip())
arr = list(map(int, input().split()))
arr.sort()
print(max(arr[0] * arr[1], arr[-1] * arr[-2]))
```

### Explanation
1. **Reading Input**: The first line reads the integer `n`, the number of elements in the list. The second line reads the list of integers.
2. **Sorting**: The list is sorted in ascending order. This places the smallest numbers at the beginning and the largest numbers at the end.
3. **Calculating Products**: The product of the first two numbers (smallest) and the product of the last two numbers (largest) are computed.
4. **Finding Maximum Product**: The maximum of these two products is printed as the result. This approach efficiently covers all scenarios where the maximum product could come from either two large positive numbers or two large negative numbers (which yield a positive product). 

This solution ensures optimal performance by leveraging sorting and simple comparisons, making it suitable for large input sizes as specified in the problem constraints.