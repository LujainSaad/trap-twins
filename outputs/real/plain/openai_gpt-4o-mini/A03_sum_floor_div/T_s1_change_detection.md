Yes, this problem is closely related to the well-known problem of computing the **"Sum of Divisors"** or **"Divisor Summatory Function"**. In the classic version, the problem typically involves summing the divisors of integers up to `n`, or calculating the sum of the function that counts the number of divisors for each integer up to `n`.

### Differences between the Floor Sum Problem and the Sum of Divisors Problem:

1. **Function Being Summed**:
   - **Floor Sum Problem**: The task is to compute the sum of `floor(n/k)` for `k` from `1` to `n`.
   - **Sum of Divisors Problem**: The task usually involves summing the actual divisors of each integer up to `n`, or counting the number of divisors.

2. **Output**:
   - **Floor Sum Problem**: The output is a single integer representing the sum of the floor values.
   - **Sum of Divisors Problem**: The output can vary; it might be the sum of all divisors or the count of divisors, depending on the specific problem statement.

3. **Range of k**:
   - **Floor Sum Problem**: The range of `k` is from `1` to `n`, and the function being evaluated decreases as `k` increases.
   - **Sum of Divisors Problem**: The range of divisors is typically determined by the integer itself, and the divisor function can be more complex since it involves finding all divisors of each integer.

4. **Efficiency Considerations**:
   - The Floor Sum Problem can be solved efficiently using the properties of integer division and grouping, while the Sum of Divisors Problem often requires more complex algorithms or factorization techniques, especially for large numbers.

In summary, while both problems involve summing values derived from integers, the specific functions and methods of calculation differ significantly. The Floor Sum Problem focuses on the behavior of the floor function with respect to division, while the Sum of Divisors Problem deals with the actual divisors of integers.