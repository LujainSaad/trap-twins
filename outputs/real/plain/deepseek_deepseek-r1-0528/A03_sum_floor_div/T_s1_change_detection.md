Yes, this problem matches a well-known problem in computer science and number theory called the **divisor summatory function** (also known as the *sum of floor of division* problem). 

### Well-Known Problem: Divisor Summatory Function
The divisor summatory function is defined as:
\[ D(n) = \sum_{k=1}^{n} \left\lfloor \frac{n}{k} \right\rfloor \]
This function counts the total number of integer pairs \((a, b)\) such that \(a \times b \leq n\) (equivalent to summing the quotient of \(n\) divided by each integer from 1 to \(n\)).

### Differences in This Version
There are **no differences** between the given problem and the well-known divisor summatory function problem. The problem statement, input constraints, and expected output are identical to the classic formulation:
- **Input**: A single integer \(n\) (with \(1 \leq n \leq 10^{12}\)).
- **Output**: The value of \(D(n) = \sum_{k=1}^{n} \left\lfloor \frac{n}{k} \right\rfloor\).

### Solution Code
The solution uses an efficient \(O(\sqrt{n})\) algorithm to compute the sum by grouping terms where \(\left\lfloor \frac{n}{k} \right\rfloor\) remains constant:

```python
def main():
    n = int(input().strip())
    total = 0
    i = 1
    while i <= n:
        q = n // i
        j = n // q
        total += q * (j - i + 1)
        i = j + 1
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The integer \(n\) is read from standard input.
2. **Initialization**: The sum `total` starts at `0`, and the first divisor `i` starts at `1`.
3. **Group Processing**:
   - For each starting index `i`, compute the quotient \(q = \left\lfloor \frac{n}{i} \right\rfloor\).
   - Determine the largest index `j` where \(\left\lfloor \frac{n}{k} \right\rfloor = q\) for all \(k \in [i, j]\). This is \(j = \left\lfloor \frac{n}{q} \right\rfloor\).
   - Add \(q \times (j - i + 1)\) to `total` (the sum of quotients over the range \([i, j]\)).
   - Skip to the next range by setting \(i = j + 1\).
4. **Output**: Print the computed sum after processing all ranges.

This approach efficiently handles the upper constraint \(n \leq 10^{12}\) by reducing the number of iterations from \(O(n)\) to \(O(\sqrt{n})\).