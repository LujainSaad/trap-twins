To solve this problem, we need to count the number of distinct pairs of weights in a sorted list that sum up to a given value K. The weights are provided in non-decreasing order, and the solution must efficiently handle large input sizes (up to 200,000 elements) without resorting to a brute-force O(n^2) approach.

### Approach
1. **Two Pointers Technique**: We use two pointers, `left` starting at the beginning of the array and `right` starting at the end. This allows us to efficiently traverse the array from both ends towards the center.
2. **Handling Sum Comparisons**:
   - If the sum of the elements at `left` and `right` equals K, we then check if the elements are the same or different.
     - **Same Elements**: If both elements are the same, the entire contiguous block from `left` to `right` consists of the same value. The number of valid pairs in this block is calculated using the combination formula `L*(L-1)/2`, where `L` is the length of the contiguous block.
     - **Different Elements**: Count the frequency of the element at `left` and the frequency of the element at `right`. The number of valid pairs is the product of these frequencies. Then, move both pointers to skip the processed elements.
   - If the sum is less than K, move the `left` pointer to the next distinct element to increase the sum.
   - If the sum is greater than K, move the `right` pointer to the previous distinct element to decrease the sum.
3. **Efficiency**: By skipping contiguous blocks of identical elements, the algorithm ensures each element is processed in constant time on average, leading to an overall O(n) time complexity, which is optimal for large inputs.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
        
    n = int(data[0])
    K = int(data[1])
    a = list(map(int, data[2:2+n]))
    
    left = 0
    right = n - 1
    res = 0
    
    while left < right:
        s = a[left] + a[right]
        if s == K:
            if a[left] == a[right]:
                L = right - left + 1
                res += L * (L - 1) // 2
                break
            else:
                count_left = 1
                temp_left = left
                while temp_left + 1 < n and a[temp_left + 1] == a[left]:
                    count_left += 1
                    temp_left += 1
                    
                count_right = 1
                temp_right = right
                while temp_right - 1 >= 0 and a[temp_right - 1] == a[right]:
                    count_right += 1
                    temp_right -= 1
                    
                res += count_left * count_right
                left = temp_left + 1
                right = temp_right - 1
        elif s < K:
            temp_left = left
            while temp_left < n and a[temp_left] == a[left]:
                temp_left += 1
            left = temp_left
        else:
            temp_right = right
            while temp_right >= 0 and a[temp_right] == a[right]:
                temp_right -= 1
            right = temp_right
            
    print(res)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of weights) and `K` (target sum). The subsequent values form the sorted list of weights.
2. **Initialization**: Two pointers, `left` (starting at 0) and `right` (starting at `n-1`), are initialized to traverse the array from both ends. The variable `res` accumulates the count of valid pairs.
3. **Traversal Loop**: The loop continues while `left` is less than `right`:
   - **Sum Calculation**: The sum `s` of the elements at `left` and `right` is computed.
   - **Sum Equals K**:
     - **Same Elements**: If the elements are the same, the entire contiguous block from `left` to `right` is considered. The number of pairs is `L*(L-1)/2` (combinations of 2 from `L` elements), and the loop breaks as all relevant pairs are counted.
     - **Different Elements**: The frequencies of the current elements at `left` and `right` are counted. The product of these frequencies is added to `res`. Both pointers are then moved to the next distinct elements.
   - **Sum Less Than K**: The `left` pointer is moved to the next distinct element to potentially increase the sum.
   - **Sum Greater Than K**: The `right` pointer is moved to the previous distinct element to potentially decrease the sum.
4. **Output**: The total count of valid pairs (`res`) is printed.

This approach efficiently handles the constraints by leveraging the sorted nature of the input and skipping duplicate elements, ensuring optimal performance.