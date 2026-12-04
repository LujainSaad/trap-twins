Yes. This is the classic "Number of Islands" / "count connected components in a grid" problem (aka LeetCode 200, basic flood‑fill / DFS/BFS on a binary grid). It is also a variant sometimes called "islands on a torus".

Exactly what is different in this version compared to the standard/well‑known problem:
- Topology: the grid is on a torus (both left↔right and top↔bottom wrap). In the standard problem the grid has boundary edges (no wrap).
- Input symbols: land is '#' and water is '.' (many statements use '1'/'0' or true/false). This is only a representation difference.
- Clarification of adjacency: this version uses 4‑neighbour adjacency (up/down/left/right). Some variants use 8‑neighbour adjacency; the canonical LeetCode problem also uses 4, so this may or may not differ depending on which "well‑known" variant you compare to.
- Edge cases caused by wrapping: when h==1 or w==1 cells wrap to themselves/each other, so connectivity behavior differs from the non‑wrapping version.

(Algorithmically the solution is the same flood‑fill / BFS / DFS approach; the only substantive algorithmic change is handling wraparound when computing neighbours.)