Yes, this problem is a variant of the **Weighted Interval Scheduling Problem**, which is a well-known problem in computer science and algorithm design.

### Similarities:
1. **Objective**: Both problems aim to select a set of non-overlapping intervals (or requests) to maximize a certain value (in this case, the total payment).
2. **Dynamic Programming Approach**: Both problems can be solved using dynamic programming combined with binary search to efficiently find non-conflicting intervals.

### Differences:
1. **Input Structure**: In the classic Weighted Interval Scheduling Problem, the intervals are typically defined by their start and end times, and each interval has an associated weight (or value). This is similar to our problem, but the specific constraints and input format may vary.
2. **Conflict Definition**: The problem specifies that two requests conflict if their intervals overlap, but a request that ends at time `t` does not conflict with one that starts at time `t`. This is a specific condition that may not be explicitly stated in all versions of the weighted interval scheduling problem.
3. **Value Constraints**: The values (payments) in this problem can be very large (up to \(10^9\)), which may not be a constraint in all versions of the weighted interval scheduling problem.
4. **Range of Inputs**: The problem allows for a large range of start and end times (up to \(10^9\)), which may require careful handling of data types and performance considerations in some implementations.

Overall, while the core concept aligns closely with the Weighted Interval Scheduling Problem, the specific constraints and definitions in this version introduce unique considerations for implementation.