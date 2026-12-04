Yes. This is the standard unweighted shortest-path-in-a-grid (maze) problem — specifically the variant with 8-neighbour (king) moves, often seen as "Shortest Path in Binary Matrix" (LeetCode 1091) or simply "grid BFS / maze shortest path".

Exact differences between this statement and typical well-known versions:

- Input symbols: this problem uses '.' for free and '#' for wall; many canonical statements use 0/1 or true/false (e.g. LeetCode uses 0 for free, 1 for blocked).
- Output metric: this problem asks for the minimum number of moves (edges) between cells. Some variants (e.g. LeetCode 1091) ask for the shortest path length measured in number of cells visited (which is moves+1). That is an off-by-one difference in the reported value depending on convention.
- Corner-cutting rule: this statement explicitly allows diagonal moves even when the two orthogonally adjacent cells are walls. Some variants forbid "corner cutting" and only allow a diagonal if at least one (or both) adjacent orthogonal cells are free.
- Neighborhoods: the common classic maze problem often permits only 4-directional moves; this version permits 8 directions.
- Guarantees: here the top-left and bottom-right cells are guaranteed free; other statements may not guarantee that and must handle start/end being blocked.
- Input/output format and limits: these are implementation details (h,w up to 1000, specific input formatting) that vary between problem sources.

Algorithmically it remains the same: treat the grid as an unweighted graph and run BFS.