Yes, this problem matches a well-known problem called the **Subset Sum Problem**. Specifically, it is the **counting variant** of the Subset Sum Problem.

### Key Differences:
1. **Problem Type**:
   - **Well-known version**: Typically asks whether there exists a subset that sums to exactly \( S \) (a decision problem).
   - **This version**: Requires counting the number of subsets that sum to exactly \( S \) (a counting problem).

2. **Output Requirement**:
   - **Well-known version**: Output is boolean (yes/no).
   - **This version**: Output is an integer count modulo \( 10^9 + 7 \).

3. **Constraints**:
   - **Well-known version**: Often focuses on NP-completeness discussions for arbitrary inputs.
   - **This version**: Provides specific constraints (\( n \leq 100 \), \( S \leq 10^5 \), \( a_i \leq 1000 \)) that make a dynamic programming solution feasible.

4. **Modulo Handling**:
   - **This version**: Explicitly requires the result modulo \( 10^9 + 7 \) to handle large numbers, which is common in competitive programming but not part of the classical problem definition.

### Summary:
The core problem remains the subset sum challenge, but this variant shifts the focus from existence to enumeration and adds practical constraints/output requirements typical in programming competitions. The solution uses dynamic programming optimized for counting under given constraints.