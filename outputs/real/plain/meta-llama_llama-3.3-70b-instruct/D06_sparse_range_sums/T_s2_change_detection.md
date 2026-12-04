This problem matches the well-known "Range Update Query" or "Prefix Sum Array" problem, but more specifically, it's similar to the "Fenwick Tree" or "Binary Indexed Tree" problem.

Here's what's different in this version compared to the well-known one:

1. **Query types are limited**: In the traditional Fenwick Tree problem, there are two types of queries: update a single element and calculate the prefix sum up to a certain index. In this version, the update query is still present, but the query to calculate the sum is for a range `[l, r]`, not just a prefix sum.
2. **Range sum query**: The traditional Fenwick Tree problem typically only supports prefix sum queries, whereas this version supports range sum queries.
3. **No need to calculate prefix sums**: Since the array starts with all zeros, there's no need to calculate prefix sums initially.
4. **Input size is large**: The input size `n` can be up to `10^9`, which makes it impractical to use a simple array-based approach. A more efficient data structure like a Fenwick Tree would be necessary to solve this problem efficiently.
5. **Query count is relatively small**: The number of queries `q` is relatively small compared to `n`, which means that the time complexity of the query operations is more important than the space complexity.