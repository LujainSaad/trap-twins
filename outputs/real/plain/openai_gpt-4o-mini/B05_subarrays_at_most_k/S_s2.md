Here's a complete Python program that solves the problem of counting the number of ways an inspector can pick a non-empty run of consecutive bus stops such that the total number of tickets sold in that run equals exactly K.

The program uses a two-pointer technique (or sliding window approach) to efficiently count the number of valid subarrays that sum to K. This method is efficient enough to handle the upper limits of the input constraints.

```python
def count_subarrays_with_sum_k(n, K, tickets):
    count = 0
    current_sum = 0
    left = 0
    
    for right in range(n):
        current_sum += tickets[right]
        
        while current_sum > K and left <= right:
            current_sum -= tickets[left]
            left += 1
        
        if current_sum == K:
            # Count all subarrays ending at 'right' and starting from any index from 'left' to 'right'
            temp_left = left
            while temp_left <= right and current_sum == K:
                count += 1
                current_sum -= tickets[temp_left]
                temp_left += 1
            # Restore current_sum for the next iteration
            current_sum += tickets[left - 1]
    
    return count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    n = int(data[0])
    K = int(data[1])
    tickets = list(map(int, data[2:n+2]))
    
    result = count_subarrays_with_sum_k(n, K, tickets)
    print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads all input at once and splits it into manageable parts. The first two values are `n` (number of stops) and `K` (target number of tickets), followed by the list of tickets sold at each stop.

2. **Counting Subarrays**: The function `count_subarrays_with_sum_k` uses a sliding window approach:
   - It maintains a `current_sum` of tickets from the left pointer to the right pointer.
   - If `current_sum` exceeds `K`, it moves the left pointer to reduce the sum.
   - If `current_sum` equals `K`, it counts all valid subarrays that can be formed with the current right pointer while adjusting the left pointer accordingly.

3. **Output**: Finally, the result is printed, which is the total count of valid subarrays.

This approach is efficient with a time complexity of O(n), making it suitable for the input limits specified in the problem.