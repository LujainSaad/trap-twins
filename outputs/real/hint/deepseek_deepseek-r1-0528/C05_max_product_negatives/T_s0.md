To solve this problem, we need to find the maximum product of any two distinct elements in an array of integers. The solution involves considering both the largest and smallest elements in the array because the maximum product can result from either the two largest positive numbers (which yield a large positive product) or the two smallest negative numbers (which, when multiplied, also yield a large positive product).

### Approach
1. **Problem Analysis**: The problem requires selecting two distinct elements from an array such that their product is maximized. The key insight is that the maximum product can be obtained either by multiplying the two largest numbers (both positive) or the two smallest numbers (both negative), as the product of two negatives is positive.
2. **Intuition**: By sorting the array, we can easily access the two smallest elements (at the beginning of the sorted array) and the two largest elements (at the end of the sorted array). The maximum product will then be the larger of the products of these two pairs.
3. **Algorithm Selection**: 
   - **Sorting**: The array is sorted to bring the smallest elements to the front and the largest elements to the end.
   - **Comparison**: Compute the product of the first two elements (smallest) and the product of the last two elements (largest), then determine the maximum of these two products.
4. **Complexity Analysis**: Sorting the array takes \(O(n \log n)\) time, which is efficient for the given constraints (n ≤ 2·10^5). The subsequent operations (accessing elements and comparing products) are constant time \(O(1)\).

### Solution Code
```python
n = int(input())
arr = list(map(int, input().split()))
arr.sort()
print(max(arr[0] * arr[1], arr[-1] * arr[-2]))
```

### Explanation
1. **Reading Input**: The first line reads the integer `n` (the number of elements in the array). The second line reads the array elements.
2. **Sorting**: The array is sorted in ascending order. This places the two smallest elements at the beginning (indices 0 and 1) and the two largest elements at the end (indices -1 and -2).
3. **Calculating Products**: The product of the first two elements (potentially two large negative numbers) and the product of the last two elements (potentially two large positive numbers) are computed.
4. **Output the Result**: The maximum of these two products is printed, which represents the largest possible product of any two distinct elements in the array.

This approach efficiently leverages sorting to access the necessary elements and ensures the solution is optimal and straightforward. The sorting step dominates the time complexity, making the solution both practical and efficient for large input sizes.