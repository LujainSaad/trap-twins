To solve this problem, we need to compute the sum of a geometric series \(a^0 + a^1 + a^2 + \ldots + a^{n-1}\) modulo \(m\) efficiently, especially given the constraints where \(n\) can be as large as \(10^{18}\). The straightforward approach of computing each term individually and summing them up is infeasible for such large \(n\). Instead, we use a recursive doubling approach that leverages the properties of geometric series to break down the problem into smaller subproblems, solving each in logarithmic time relative to \(n\).

### Approach
1. **Special Cases Handling**:
   - **Case \(a = 0\)**: The sum is always \(1 \mod m\) because \(a^0 = 1\) and all subsequent terms are \(0\).
   - **Case \(a = 1\)**: The sum simplifies to \(n \mod m\) since each term is \(1\), and there are \(n\) terms.

2. **Geometric Series Sum for \(a \neq 0, 1\)**:
   - **Base Case**: For \(n = 1\), the sum is \(1 \mod m\) and the next power is \(a \mod m\).
   - **Recursive Doubling**:
     - **Even \(n\)**: The sum can be split into two halves. The sum of the first half \(S_1\) and the sum of the second half, which is \(a^{n/2}\) times the first half. Thus, the total sum is \(S_1 \times (1 + a^{n/2})\).
     - **Odd \(n\)**: The sum can be expressed as the sum of the first \(n-1\) terms (which is even) plus the last term \(a^{n-1}\). Alternatively, it can be derived using the formula \(S = S_1 + a^t \times (S_1 + a^t)\), where \(t = \lfloor n/2 \rfloor\).

3. **Iterative Chain Processing**:
   - To avoid recursion depth issues and stack overflow for large \(n\), we process the problem iteratively. We first build a chain of values by repeatedly halving \(n\) until we reach 1. We then process this chain in reverse, computing the sum and next power for each value in the chain using the results from smaller values.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    a = int(data[0])
    n = int(data[1])
    m = int(data[2])
    
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        chain = []
        k = n
        while k > 1:
            chain.append(k)
            k = k // 2
        
        memo = {1: (1 % m, a % m)}
        
        for k in reversed(chain):
            t = k // 2
            S1, P1 = memo[t]
            if k % 2 == 0:
                S_val = S1 * (1 + P1) % m
                P_val = P1 * P1 % m
                memo[k] = (S_val, P_val)
            else:
                S_val = (S1 + P1 * (S1 + P1)) % m
                P_val = P1 * P1 % m * a % m
                memo[k] = (S_val, P_val)
                
        result = memo[n][0]
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers \(a\), \(n\), and \(m\).
2. **Special Cases Handling**:
   - If \(a = 0\), the output is \(1 \mod m\) because only the first term \(a^0 = 1\) is non-zero.
   - If \(a = 1\), the output is \(n \mod m\) since each of the \(n\) terms is 1.
3. **Building the Chain**:
   - For \(a \neq 0, 1\), we decompose \(n\) into a chain of values by repeatedly halving \(n\) until it becomes 1. This chain helps in iteratively computing the results from the smallest to the largest value.
4. **Base Case Initialization**: The base case for \(n = 1\) is initialized as \((1 \mod m, a \mod m)\).
5. **Processing the Chain**:
   - For each value \(k\) in the reversed chain (from smallest to largest), we compute the sum \(S\) and the next power \(P\):
     - **Even \(k\)**: The sum \(S\) is \(S_1 \times (1 + P_1) \mod m\), and the next power \(P\) is \(P_1^2 \mod m\).
     - **Odd \(k\)**: The sum \(S\) is \(S_1 + P_1 \times (S_1 + P_1) \mod m\), and the next power \(P\) is \(P_1^2 \times a \mod m\).
6. **Output Result**: The result for the original \(n\) is the sum \(S\) stored in `memo[n][0]`.

This approach efficiently computes the geometric series sum in \(O(\log n)\) time, making it suitable for very large \(n\).