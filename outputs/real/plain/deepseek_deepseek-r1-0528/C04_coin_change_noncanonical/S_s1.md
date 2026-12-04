To solve this problem, we need to determine the minimum number of stamps required to form exactly the total value \( X \) using stamps of given denominations. The denominations are unique and satisfy the condition that each value divides the next one, starting with 1. This property ensures that the greedy algorithm—where we always use the largest possible denomination first—will yield the optimal solution.

### Approach
1. **Problem Analysis**: The problem involves finding the minimal number of stamps to sum exactly to \( X \) given that each stamp denomination \( s_i \) divides the next denomination \( s_{i+1} \). This divisibility condition implies that the denominations form a canonical coin system, where the greedy algorithm (using the largest denominations first) is guaranteed to produce the minimal number of stamps.
2. **Intuition**: By processing the denominations from largest to smallest, we can use as many of the largest denomination as possible without exceeding \( X \), then proceed to the next largest denomination with the remaining value, and so on. This approach minimizes the number of stamps because using larger denominations reduces the remaining value more quickly.
3. **Algorithm Selection**: The greedy algorithm is chosen due to the canonical nature of the denominations. The algorithm involves:
   - Sorting the denominations in descending order.
   - Iterating through each denomination, using as many as possible of the current denomination without exceeding the remaining value \( X \).
   - Updating the remaining value \( X \) by taking the modulus after each step.
   - Summing the count of stamps used.
4. **Complexity Analysis**: The algorithm processes each denomination once, making it \( O(n) \), where \( n \) is the number of denominations (up to 10). This is efficient given the constraints.

### Solution Code
```python
def main():
    import sys
    n, X = map(int, sys.stdin.readline().split())
    stamps = list(map(int, sys.stdin.readline().split()))
    stamps.reverse()
    
    total_stamps = 0
    for s in stamps:
        if X == 0:
            break
        if s <= X:
            total_stamps += X // s
            X %= s
    print(total_stamps)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line of input contains \( n \) (number of denominations) and \( X \) (target value). The second line contains the denominations in increasing order.
2. **Reversing Denominations**: The denominations list is reversed to process them from largest to smallest, which is crucial for the greedy approach.
3. **Greedy Processing**: For each denomination \( s \):
   - If \( X \) becomes zero, the loop breaks early as no more stamps are needed.
   - If \( s \) is less than or equal to the remaining \( X \), the maximum number of stamps of denomination \( s \) that can be used without exceeding \( X \) is calculated (using integer division).
   - The count of these stamps is added to `total_stamps`.
   - The remaining value \( X \) is updated to the remainder after division by \( s \).
4. **Output Result**: The total count of stamps used is printed.

This approach efficiently minimizes the number of stamps by leveraging the divisibility property of the denominations, ensuring optimality through the greedy algorithm.