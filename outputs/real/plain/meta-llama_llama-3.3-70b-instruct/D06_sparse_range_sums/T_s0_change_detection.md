Yes, this problem matches the well-known problem of "Range Sum Query" or "Fenwick Tree" problem.

The differences in this version compared to the well-known one are:

1. **Query types**: In the traditional Fenwick Tree problem, there are usually two types of queries: "update" (or "add") and "query" (or "sum"). In this version, the query types are "1 p x" (add x to ap) and "2 l r" (print a_l + ... + a_r), which are similar but with different notation.
2. **Input format**: The input format is different. In the traditional problem, the input usually consists of an array of initial values, followed by a series of queries. In this version, the input consists of a single line with the number of elements (n) and the number of queries (q), followed by q lines of queries.
3. **Array initialization**: In the traditional problem, the array is usually initialized with some values. In this version, the array starts with all zeros.
4. **Query output**: In the traditional problem, the query output is usually the sum of the elements in the range. In this version, the query output is also the sum of the elements in the range, but it is printed for each query of type "2 l r".
5. **No explicit array size limit**: In the traditional problem, the array size is usually limited to a certain range (e.g., 10^5). In this version, the array size can be up to 10^9, which requires a more efficient data structure (like a Fenwick Tree) to handle the queries.

Overall, the problem is similar to the traditional Fenwick Tree problem, but with some modifications to the input format, query types, and array initialization.