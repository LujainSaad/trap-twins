The problem is a well-known variation of the "Subarray Sum" problem, specifically the "Count Subarrays with Sum at Most K" variant. The classic problem involves counting the number of contiguous subarrays where the sum is less than or equal to a given threshold \( K \). 

### Key Similarities:
1. **Problem Type**: Both problems require counting non-empty contiguous subarrays based on a sum constraint.
2. **Input Constraints**: The input consists of non-negative integers, allowing efficient solutions using a sliding window or two-pointer technique.
3. **Solution Approach**: The optimal solution leverages prefix sums and a sliding window to achieve \( O(n) \) time complexity, which is crucial given the constraints \( n \leq 2 \cdot 10^5 \).

### Key Differences:
1. **Sum Constraint**: The classic problem often asks for subarrays with sum **exactly** \( K \), which typically requires a hash map to store prefix sums for constant-time lookups. In contrast, this problem asks for sums **at most** \( K \) (i.e., \( \leq K \)), which simplifies the solution to a sliding window approach without needing a hash map.
2. **Array Elements**: The classic problem might handle arrays with negative numbers, complicating the sliding window approach. Here, the array elements are non-negative, ensuring prefix sums are non-decreasing and allowing a straightforward two-pointer technique.
3. **Efficiency Focus**: The solution for this problem must efficiently handle large inputs (\( n \leq 2 \cdot 10^5 \)), emphasizing an \( O(n) \) approach. The classic problem might allow \( O(n^2) \) for smaller inputs but not here.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    prefix = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + a[i - 1]
        
    left = 0
    count = 0
    for right in range(1, n + 1):
        while left < right and prefix[right] - prefix[left] > K:
            left += 1
        count += (right - left)
        
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of elements) and \( K \) (maximum allowed subarray sum). The next \( n \) values form the array \( a \).
2. **Prefix Sum Calculation**: A prefix sum array is constructed where each element at index \( i \) represents the sum of the first \( i \) elements of the original array. This allows the sum of any subarray to be computed in constant time.
3. **Sliding Window Technique**: 
   - **Initialization**: The left pointer starts at 0, and the count of valid subarrays starts at 0.
   - **Window Adjustment**: For each right pointer (from 1 to \( n \)), the left pointer is moved forward until the subarray sum \( \text{prefix}[\text{right}] - \text{prefix}[\text{left}] \leq K \). This ensures the window contains only valid subarrays.
   - **Counting Valid Subarrays**: The number of valid subarrays ending at \( \text{right} - 1 \) is \( \text{right} - \text{left} \), which is added to the total count.
4. **Output**: The total count of valid subarrays is printed.

This approach efficiently counts all valid subarrays in \( O(n) \) time by leveraging the non-decreasing property of prefix sums and a sliding window that adjusts dynamically.