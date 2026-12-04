Yes. This is the classic "count lattice paths with forbidden points" problem, commonly known as "Blocked Grid" (appears on AtCoder and in many competitive programming collections). The standard solution is to sort the blocked cells (plus the destination) and use combinatorics (nCr) with inclusion/exclusion / DP over the k blocked points.

Exactly what differs in this version from the usual/other variants:
- Constraints: here h,w ≤ 1e5 and k ≤ 2000. Many simpler variants (e.g. AtCoder DP "Grid 1" style) have small h,w (≤ 1000) and use straightforward DP on the whole grid; this version forces a combinatorial approach because h*w can be huge.
- Obstacles: k is given as a list of blocked cells (k ≤ 2000). Some other variants give arbitrary obstacle patterns or k up to hw.
- Moves: still only right or down (same as the standard problem).
- Start/end: this statement explicitly guarantees (1,1) and (h,w) are never blocked (some variants may not state this).
- Modulus: answer is required modulo 1e9+7 (common, but not universal).
- Required algorithmic approach: because of the large h,w and small k, the intended solution is factorials + modular inverses + subtracting paths that pass through earlier blocked cells (i.e., combinatorics + inclusion-exclusion), whereas variants with small grids use dynamic programming over the grid.

(Implementation details and input/output format are standard for competitive versions of the problem.)