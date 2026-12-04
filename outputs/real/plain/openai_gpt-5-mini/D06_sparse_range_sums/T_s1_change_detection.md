Yes. This is the standard "point update, range sum query" problem (commonly solved with a Fenwick tree / Binary Indexed Tree). It is also known as RSQ (Range Sum Query) with point updates.

Differences in this version compared to the usual textbook/contest statement:
- n can be as large as 10^9 (instead of a small upper bound like 2·10^5), so you cannot allocate an array of size n; you must treat the array as sparse (e.g. use coordinate compression or a map).
- q ≤ 10^5, so only up to q distinct positions can be touched — this is why compression is applicable.
- Update values x may be negative (−10^9 ≤ x ≤ 10^9).
- Sum queries may ask ranges that include positions never updated; those positions contribute zero.
- Sums can exceed 32-bit integers (use 64-bit).
- The problem guarantees at least one type‑2 query (minor input guarantee).

Everything else (point add and inclusive range sum queries, array initially zeros, online processing) matches the classic RSQ / Fenwick Tree problem.