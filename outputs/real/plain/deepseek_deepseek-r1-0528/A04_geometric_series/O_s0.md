To solve this problem, we need to compute the sum of a geometric series modulo \( m \). The geometric series is given by \( S = a^0 + a^1 + a^2 + \ldots + a^{n-1} \mod m \), where \( a \), \( n \), and \( m \) are given integers. The challenge is to compute this efficiently, especially given the constraints where \( n \) can be as large as \( 10^6 \).

### Approach
1. **Problem Analysis**: The problem involves calculating the sum of the first \( n \) terms of a geometric series modulo \( m \). The key observations are:
   - If \( a \mod m = 0 \), the sum simplifies to \( 1 \mod m \) because all terms except the first (which is \( a^0 = 1 \)) will be zero.
   - If \( a \mod m = 1 \), each term in the series is 1, so the sum is \( n \mod m \).
   - For other values of \( a \), we compute the sum iteratively, keeping track of the current term and updating the total sum modulo \( m \) at each step to avoid overflow and ensure efficiency.

2. **Algorithm Selection**:
   - **Special Cases Handling**: Directly compute the result if \( a \mod m \) is 0 or 1.
   - **Iterative Summation**: For other values, iterate \( n \) times, each time updating the sum by adding the current term (initially 1) and then updating the current term by multiplying it with \( a \mod m \). This ensures numbers remain manageable (within \( m \)) and the solution is efficient with \( O(n) \) time complexity.

3. **Complexity Analysis**: The algorithm efficiently handles the constraints:
   - **Time Complexity**: \( O(n) \) for the iterative approach, which is feasible since \( n \leq 10^6 \).
   - **Space Complexity**: \( O(1) \) as only a few variables are used.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    a %= m
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        total = 0
        current = 1
        for _ in range(n):
            total = (total + current) % m
            current = (current * a) % m
        print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \( a \), \( n \), and \( m \).
2. **Modulo Reduction**: Immediately reduce \( a \) modulo \( m \) to simplify further calculations.
3. **Special Cases Handling**:
   - **Case \( a \equiv 0 \mod m \)**: The sum is \( 1 \mod m \) because all terms except \( a^0 \) are zero.
   - **Case \( a \equiv 1 \mod m \)**: Each term is 1, so the sum is \( n \mod m \).
4. **General Case**: For other values of \( a \):
   - Initialize `total` to 0 and `current` term to 1.
   - Iterate \( n \) times:
     - Add the current term to `total` modulo \( m \).
     - Update the current term by multiplying it with \( a \mod m \).
5. **Output**: Print the computed `total` after processing all terms.

This approach efficiently handles all edge cases and leverages modulo arithmetic to keep computations manageable within the constraints.