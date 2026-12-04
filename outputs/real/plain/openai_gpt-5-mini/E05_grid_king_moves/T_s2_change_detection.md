Yes. It's the classic unweighted shortest-path-in-a-grid problem (often called "maze shortest path" or "grid BFS"; or the "king's shortest path" variant when diagonals are allowed).

Exactly what differs in this version from the most common textbook variant:
- Movement connectivity: the common textbook variant usually allows only 4 orthogonal moves (up/down/left/right). This version allows 8 moves (orthogonal + diagonal).
- Corner-cutting rule: some diagonal-allowing variants forbid moving diagonally past a corner when both adjacent orthogonal cells are walls (i.e., require the two orthogonal neighbours to be free). This problem explicitly allows diagonal moves even when those adjacent orthogonal cells are walls.
- Everything else is the same as the standard unweighted grid BFS: cells are free or blocked, moves cost 1, start/top-left and goal/bottom-right are free, and you must output the minimum move count or −1 if unreachable.