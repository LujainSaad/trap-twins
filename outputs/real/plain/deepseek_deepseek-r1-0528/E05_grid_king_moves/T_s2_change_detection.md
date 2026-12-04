Yes, this problem matches the well-known **8-direction grid shortest path problem** (also known as the "King's move" problem in grid pathfinding). 

### Key Differences from the Classic Version:
1. **Diagonal Move Clarification**:  
   The problem explicitly states that diagonal moves are allowed even when both horizontally/vertically adjacent cells are walls. This is actually the standard behavior in the classic 8-direction problem, but the problem statement emphasizes this point to eliminate potential ambiguity. In classic formulations, this is often assumed without explicit clarification.

2. **No Additional Constraints**:  
   Unlike some variations (e.g., where diagonal moves might cost differently or require specific conditions), this problem treats all 8 moves uniformly with a cost of 1 per move. The classic problem typically shares this characteristic.

### Summary of Differences:
| Aspect                | Classic 8-Direction Problem        | This Problem                       |
|-----------------------|------------------------------------|------------------------------------|
| **Move Directions**   | 8 directions (including diagonals) | Same (8 directions)               |
| **Move Cost**         | 1 per move                         | 1 per move                        |
| **Diagonal Condition**| No adjacency restrictions          | Explicitly clarified (no restrictions) |
| **Start/End Points**  | Top-left to bottom-right           | Same (top-left to bottom-right)   |

The solution approach (BFS for unweighted moves) remains identical to the classic problem. The explicit clarification about diagonal moves does not change the algorithm but ensures correct interpretation of valid moves.