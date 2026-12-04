Yes — this is the standard "Maximum Circular Subarray" problem (also known as the circular version of the Maximum Subarray / Kadane problem; e.g. LeetCode 918).

Exact differences in this statement compared to the common formulations:
- Input/output formatting and limits: here n is up to 2·10^5 and ai are in the range [−10^9, 10^9]. (Other sources may use different bounds.)
- The statement explicitly says the chosen stretch must be non-empty. (Some variants allow the empty subarray with sum 0; this one does not.)
- The problem asks only for the maximum sum, not for the indices or the subarray itself.
- Wording: tiles on a ring and "uses each tile at most once" is just a restatement of the usual circular-array constraint (no difference in semantics).

Other than those presentation/constraint differences, the problem is the same well-known circular maximum subarray problem solved by Kadane's algorithm plus the total-minus-min-subarray trick (with the usual all-negative special case).