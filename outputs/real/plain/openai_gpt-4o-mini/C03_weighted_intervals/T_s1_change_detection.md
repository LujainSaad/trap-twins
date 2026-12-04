Yes, this problem closely resembles the **Weighted Interval Scheduling Problem**, which is a well-known problem in computer science and optimization.

### Similarities:
1. **Objective**: Both problems aim to select a set of non-overlapping intervals (or requests) to maximize a certain value (payment or weight).
2. **Intervals**: Both involve intervals defined by a start time and an end time.
3. **Dynamic Programming**: Both can be solved using dynamic programming techniques, often combined with binary search to efficiently find non-conflicting intervals.

### Differences:
1. **Input Format**: In the classic Weighted Interval Scheduling Problem, the intervals are typically defined with a start and end time along with a weight (or value). The input format is similar, but the problem statement may vary in context (e.g., jobs, tasks, etc.).
2. **Conflict Definition**: In this problem, the definition of conflict is that two intervals overlap, but an interval that ends at time `t` does not conflict with one that starts at time `t`. This specific definition is crucial and may not be explicitly stated in all versions of the weighted interval scheduling problem.
3. **Constraints**: The constraints on the values (payments) and the number of requests (up to 200,000) are specific to this problem and may differ in other formulations of the weighted interval scheduling problem.
4. **Output Requirement**: This problem specifically asks for the maximum total payment, while other formulations might focus on different metrics or outputs.

Overall, while the core idea of maximizing the total value of non-overlapping intervals is the same, the specific context, definitions, and constraints make this version unique.