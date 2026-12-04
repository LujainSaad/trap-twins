Yes, this problem is closely related to the well-known **"Subset Sum Problem."** The Subset Sum Problem is a classic problem in computer science and combinatorial optimization, where the goal is to determine whether there exists a subset of a given set of integers that sums up to a specific target value.

### Key Differences Between the Problems:

1. **Objective**:
   - **Subset Sum Problem**: The objective is typically to determine if there exists at least one subset of the given integers that sums to the target value \( S \).
   - **Exact Sum Problem**: The objective here is to count the total number of subsets that sum exactly to \( S \). This involves not just checking for existence but also enumerating all valid subsets.

2. **Output**:
   - **Subset Sum Problem**: The output is usually a boolean value (true or false) indicating whether such a subset exists.
   - **Exact Sum Problem**: The output is an integer representing the count of all subsets that sum to \( S \), often modulo \( 10^9 + 7 \).

3. **Dynamic Programming Table**:
   - In the **Subset Sum Problem**, the dynamic programming approach typically uses a boolean array to track whether a sum can be achieved.
   - In the **Exact Sum Problem**, the dynamic programming approach uses an integer array to count the number of ways to achieve each possible sum.

4. **Constraints**:
   - The constraints in the Exact Sum Problem (e.g., \( n \leq 100 \) and \( S \leq 10^5 \)) are designed to allow for counting solutions, while the Subset Sum Problem may not have such explicit counting requirements.

In summary, while both problems are related and can be solved using dynamic programming techniques, the Exact Sum Problem extends the Subset Sum Problem by requiring a count of all valid subsets rather than just checking for their existence.