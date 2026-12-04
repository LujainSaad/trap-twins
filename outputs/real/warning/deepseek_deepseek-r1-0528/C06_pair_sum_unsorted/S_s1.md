To solve this problem, we need to count the number of distinct pairs of weights in a sorted list such that their sum equals a given value \( K \). The weights are provided in non-decreasing order, and we must efficiently handle large input sizes, possibly up to \( 2 \times 10^5 \) elements.

### Approach
1. **Two Pointers Technique**: Given that the array is sorted, we can use two pointers, one starting at the beginning (left) and the other at the end (right) of the array. This allows us to efficiently explore pairs that sum to \( K \).
2. **Handling Duplicates**: When the sum of the elements at the left and right pointers equals \( K \), we need to account for duplicates. If the elements at both pointers are the same, all elements between them are the same, and the number of valid pairs is the combination \( \binom{n}{2} \), where \( n \) is the count of these elements.
3. **Distinct Elements**: If the elements at the pointers are different, we count the number of duplicates for each element. The total pairs for this segment is the product of the counts of duplicates for the left and right elements.
4. **Adjusting Pointers**: Depending on whether the current sum is less than or greater than \( K \), we move the left pointer rightwards (to increase the sum) or the right pointer leftwards (to decrease the sum), skipping duplicates to optimize the process.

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
    arr = list(map(int, data[2:2+n]))
    
    left = 0
    right = n - 1
    ans = 0
    
    while left < right:
        total = arr[left] + arr[right]
        if total == K:
            if arr[left] == arr[right]:
                count_same = right - left + 1
                ans += count_same * (count_same - 1) // 2
                break
            else:
                temp_left = left
                while temp_left < right and arr[temp_left] == arr[left]:
                    temp_left += 1
                count_left = temp_left - left
                
                temp_right = right
                while temp_right > left and arr[temp_right] == arr[right]:
                    temp_right -= 1
                count_right = right - temp_right
                
                ans += count_left * count_right
                
                left = temp_left
                right = temp_right
        elif total < K:
            temp_left = left
            while temp_left < right and arr[temp_left] == arr[left]:
                temp_left += 1
            left = temp_left
        else:
            temp_right = right
            while temp_right > left and arr[temp_right] == arr[right]:
                temp_right -= 1
            right = temp_right
            
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of weights) and \( K \) (target sum). The subsequent values form the sorted list of weights.
2. **Initialization**: Two pointers, `left` (starting at 0) and `right` (starting at \( n-1 \)), are initialized to traverse the array from both ends towards the center.
3. **Processing Pairs**:
   - **Sum Equals \( K \)**: 
     - If the elements at `left` and `right` are the same, all elements between them are identical. The number of valid pairs is calculated as \( \binom{\text{count\_same}}{2} \), and the loop breaks as all pairs are counted.
     - If the elements differ, the counts of duplicates for both elements are calculated. The total pairs for this segment is the product of these counts.
   - **Sum Less Than \( K \)**: The left pointer is moved rightwards, skipping duplicates, to increase the sum.
   - **Sum Greater Than \( K \)**: The right pointer is moved leftwards, skipping duplicates, to decrease the sum.
4. **Output**: The total count of valid pairs is printed.

This approach efficiently handles the constraints by leveraging the sorted nature of the array and skipping duplicates, ensuring optimal performance.