Yes. This is the classical "Subset Sum" problem (more precisely the counting version of the 0/1 knapsack / subset-sum problem).

Exact differences in this version compared to the most common well-known formulations:

- Objective: the well-known decision version asks "is there a subset summing to S?" (YES/NO). This version asks to count how many subsets sum to S.
- Modulo: this problem asks the count modulo 10^9+7; the standard decision problem has no modulo.
- Problem type clarified: this is the 0/1 (each element used at most once) counting subset-sum. It is not the unbounded coin-change problem (which allows repeated use of an element).
- Input constraints given explicitly: n ≤ 100, S ≤ 10^5, ai ≤ 1000. (These bounds make the pseudo-polynomial DP O(n·S) feasible.) The classical NP-complete statement of subset-sum usually does not fix polynomial-bounded S.
- Element values: here ai ≥ 1 (positive). Some counting variants allow zeros, which affect counts (zeros multiply counts by powers of two); that complication is absent here.

Those are the precise differences.