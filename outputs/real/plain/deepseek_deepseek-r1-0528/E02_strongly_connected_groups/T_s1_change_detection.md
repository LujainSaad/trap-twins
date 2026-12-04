Yes, this problem matches the well-known **Strongly Connected Components (SCC)** problem in directed graphs. The task of counting groups where "you can travel from each one to the other" directly corresponds to counting SCCs, as an SCC is defined as a maximal subgraph where every node is mutually reachable from every other node.

### Differences in This Version:
1. **Output Simplification**:  
   The classic SCC problem often requires listing all components or their sizes. Here, only the **count of SCCs** is needed, not their composition or sizes.

2. **Input Constraints**:  
   The problem specifies large constraints (up to 200,000 nodes and edges), requiring an efficient linear-time solution like Kosaraju's algorithm (as implemented) or Tarjan's algorithm.

3. **No Additional Processing**:  
   Unlike variants that might ask for the largest SCC, topological ordering of components, or condensation graphs, this problem solely requires the total number of SCCs.

### Summary:
- **Well-Known Problem**: Strongly Connected Components (SCC) in directed graphs.  
- **Key Difference**: This version outputs only the count of SCCs, omitting details about component contents or structure.  
- **Algorithm Used**: Kosaraju's algorithm (efficient for large graphs, with two DFS passes).