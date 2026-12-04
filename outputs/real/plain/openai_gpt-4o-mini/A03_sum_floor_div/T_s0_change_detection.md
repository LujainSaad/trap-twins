Yes, this problem is closely related to the well-known problem of computing the **"Sum of Divisors"** or **"Divisor Summatory Function"**. In the classic version of this problem, we typically compute the sum of all divisors of a number \( n \) or the sum of the function \( \sigma(n) \), which counts the number of divisors of integers up to \( n \).

### Differences between the two problems:

1. **Function Being Summed**:
   - In the classic "Sum of Divisors" problem, we often compute the sum of the divisors of \( n \) or the number of divisors for each integer up to \( n \).
   - In this problem, we are summing the values of the floor function \( \text{floor}(n/i) \) for \( i \) from \( 1 \) to \( n \).

2. **Range of Summation**:
   - The classic problem may involve summing over all divisors or counting divisors for each integer up to \( n \).
   - Here, we specifically compute the sum of \( \text{floor}(n/i) \) for each integer \( i \) from \( 1 \) to \( n \).

3. **Output**:
   - The output in the classic problem is often the total sum of divisors or counts of divisors.
   - In this problem, the output is the accumulated sum of the floor values, which is a different mathematical operation.

4. **Efficiency Considerations**:
   - The classic divisor summation problems can often be solved using prime factorization or sieve methods.
   - This problem uses a more direct approach by leveraging the properties of the floor function and the fact that many values of \( \text{floor}(n/i) \) are the same for ranges of \( i \).

5. **Mathematical Interpretation**:
   - The classic problem relates to number theory and the distribution of divisors.
   - This problem is more focused on the behavior of the floor function and its summation properties.

In summary, while both problems involve summation over integers and can be related to divisor functions, they differ significantly in the specific function being summed, the range of summation, and the mathematical interpretation of the results.