This problem matches the well-known problem of calculating the sum of a geometric series. 

Here are the differences between this version and the well-known one:

1. **Modulo operation**: The well-known problem typically asks for the exact sum, whereas this version asks for the sum modulo `m`.
2. **Large input values**: This version allows for very large input values (`n` can be up to 10^18), which requires the use of modular arithmetic and efficient exponentiation algorithms to avoid overflow.
3. **Constraints on input values**: The well-known problem often doesn't have specific constraints on the input values, whereas this version has constraints such as `0 ≤ a ≤ 10^9`, `1 ≤ n ≤ 10^18`, and `1 ≤ m ≤ 10^9`. 

Note that the formula used to solve this problem, `(a^n - 1) / (a - 1)`, is the same as the formula for the sum of a geometric series. However, the use of modular arithmetic and the specific constraints on the input values make this problem distinct.