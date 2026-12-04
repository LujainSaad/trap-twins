Yes, this problem matches the well-known problem "Range Sum Query" or "Fenwick Tree" problem.

Here's what's different in this version compared to the well-known one:

1. **Query types**: The traditional Fenwick Tree problem typically only supports two types of queries: update (add a value to a single index) and range sum query (get the sum of a range of indices). This version has the same two query types, but they are represented as "1 p x" and "2 l r" respectively.
2. **Input format**: The input format is different. The traditional problem typically takes the array as input, followed by the queries. This version takes the size of the array and the number of queries as input, and then the queries themselves.
3. **Array initialization**: The traditional problem typically starts with a given array, whereas this version starts with an array of all zeros.
4. **No explicit array size limit**: While the traditional problem may have an explicit array size limit (e.g., 10^5), this version has a much larger limit (10^9), which requires more efficient memory management.
5. **Query range**: The traditional problem typically allows queries on any range of indices, whereas this version requires the range to be within the bounds of the array (1 ≤ l ≤ r ≤ n).

Overall, the core problem remains the same: efficiently updating and querying the sum of ranges in an array. The differences are mainly in the input format, array initialization, and query representation.