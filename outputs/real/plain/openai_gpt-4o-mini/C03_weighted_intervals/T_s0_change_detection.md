Yes, this problem is closely related to the **Weighted Interval Scheduling Problem**, which is a well-known problem in computer science and operations research.

### Similarities:
1. **Objective**: Both problems aim to select a set of non-overlapping intervals (or requests) such that the total weight (or payment) is maximized.
2. **Dynamic Programming Approach**: Both problems can be solved using dynamic programming combined with binary search to efficiently find the last non-conflicting interval.

### Differences:
1. **Input Format**: 
   - In the Weighted Interval Scheduling Problem, the intervals are typically defined by their start and end times, and weights (or values) are associated with each interval. This is similar to our problem.
   - However, the input constraints and the specific format (like the range of values for start and end times) may vary.

2. **Conflict Definition**: 
   - In this problem, two requests are considered conflicting if their intervals overlap, but a request that ends at time \( t \) does not conflict with one that starts at time \( t \). This is a specific definition of non-overlapping intervals that might not be explicitly stated in all versions of the Weighted Interval Scheduling Problem.
   - In some formulations of the Weighted Interval Scheduling Problem, the definition of overlapping intervals may vary, which could lead to different implementations.

3. **Constraints**: 
   - The constraints in this problem are specifically defined (e.g., \( 1 \leq n \leq 2 \times 10^5 \) and \( 0 \leq s_i < e_i \leq 10^9 \)), which may not be the same in all versions of the Weighted Interval Scheduling Problem. The large range for start and end times also necessitates careful handling of data types and performance considerations.

4. **Output**: 
   - The output in this problem is specifically the maximum total payment, while in some versions of the Weighted Interval Scheduling Problem, the output might be the actual intervals selected or the maximum weight itself without any specific context.

In summary, while this problem is fundamentally similar to the Weighted Interval Scheduling Problem, the specific definitions, constraints, and input/output requirements create distinctions that may affect implementation and approach.