Yes, this problem matches the well-known **"Maximum XOR Subarray"** problem. It is a classic problem in computer science that involves finding a contiguous subarray with the maximum bitwise XOR value.

### Key Differences from Well-Known Versions
While the core problem remains identical, there are subtle differences in constraints and implementation details:

1. **Input Size Constraints**  
   - Well-known version: Often tested with smaller constraints (e.g., \( n \leq 10^4 \))  
   - This version: Handles \( n \leq 2 \cdot 10^5 \), requiring an efficient \( O(n \log \text{max\_value}) \) solution

2. **Value Range**  
   - Well-known version: Typically uses 32-bit integers  
   - This version: Explicitly specifies \( 0 \leq a_i < 2^{30} \), allowing optimization for 30-bit numbers

3. **Empty Subarray Handling**  
   - Well-known version: Sometimes allows empty subarrays (XOR=0)  
   - This version: Requires non-empty subarrays (as stated in the problem)

4. **Algorithmic Focus**  
   - Well-known version: Often introduces Trie optimization as an advanced concept  
   - This version: Necessitates Trie usage due to large input size, making brute-force \( O(n^2) \) infeasible

### Core Solution Approach
The solution leverages:
1. **Prefix XOR Array**: Transforms subarray XOR into finding two indices in a prefix array.
2. **Binary Trie**: Efficiently computes maximum XOR pairs in \( O(\log \text{max\_value}) \) per operation.

The algorithm remains consistent with the standard solution for the Maximum XOR Subarray problem, adapted to meet the given constraints.