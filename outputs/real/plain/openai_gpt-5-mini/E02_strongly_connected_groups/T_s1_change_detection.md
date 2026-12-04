Yes — this is the classical Strongly Connected Components (SCC) problem (solved by Kosaraju's or Tarjan's algorithm).  

Exact differences in this version compared to the standard SCC problem:
- There are effectively no algorithmic differences: the task is exactly to find/count SCCs in a directed graph.
- This statement only asks you to print the number of SCCs (some textbook/contest variants ask to also output the component labels, sizes, or a topological order of the condensation graph).
- Input specifics: nodes are 1..n, m and n up to 2·10^5, and m may be 0 (these are just parameter/format details, not a change of problem).  

So aside from the limited output requirement and the given input bounds/format, this is the standard SCC-count problem.