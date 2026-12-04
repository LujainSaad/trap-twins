Yes — this is the Josephus problem, specifically the special case with k = 2 (often called the "every second person" Josephus problem).

Differences from the most general/well-known Josephus formulation:
- k is fixed to 2 here (the general Josephus problem allows any k).
- Numbering and answer are 1-based (people numbered 1..n). Some statements/useful formulas use 0-based indexing.
- The counting starts at person 1 and therefore the first person eliminated is person 2. (Some variants may start counting/eliminating from a different initial position.)
- The input constraint n ≤ 10^18 is explicit here, so solutions must handle very large n (closed-form/bit tricks rather than simulation). 

Otherwise this is exactly the standard Josephus-last-survivor problem for k = 2, whose closed-form solution is: if n = 2^m + l with 0 ≤ l < 2^m, the survivor is 2·l + 1.