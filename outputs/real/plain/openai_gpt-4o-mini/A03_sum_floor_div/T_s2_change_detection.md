Yes, this problem is closely related to the well-known problem of calculating the **"Sum of Divisors"** or the **"Divisor Summatory Function"**. In the classic version, the goal is often to compute the sum of all divisors of a number \( n \), or to compute the sum of the function \( \sigma(n) \), which is the sum of all positive divisors of \( n \).

### Differences between the two problems:

1. **Function Being Summed**:
   - **Sum of Divisors**: The classic problem involves summing the divisors of \( n \) directly, i.e., \( \sigma(n) = d_1 + d_2 + ... + d_k \) where \( d_i \) are the divisors of \( n \).
   - **Floor Sum**: In this problem, we are summing the values of \( \text{floor}(n/i) \) for \( i \) from \( 1 \) to \( n \), which is not directly related to the divisors of \( n \).

2. **Range of Summation**:
   - **Sum of Divisors**: The summation is typically over the divisors of \( n \), which can be significantly fewer than \( n \) itself.
   - **Floor Sum**: The summation is over all integers from \( 1 \) to \( n \), which means we are considering every integer in that range.

3. **Mathematical Properties**:
   - **Sum of Divisors**: The properties and behavior of the sum of divisors function are well-studied, particularly in number theory, and have specific formulas and algorithms for efficient computation.
   - **Floor Sum**: The floor sum has a different behavior and is often analyzed in terms of its growth and distribution, particularly how it can be computed efficiently using ranges of constant values.

4. **Output**:
   - **Sum of Divisors**: The output is the total of the divisors of \( n \).
   - **Floor Sum**: The output is the total of the floor values of \( n/i \) for all \( i \) from \( 1 \) to \( n \).

In summary, while both problems involve summation and can be approached using similar techniques, they focus on different mathematical functions and properties, leading to different computational strategies and results.