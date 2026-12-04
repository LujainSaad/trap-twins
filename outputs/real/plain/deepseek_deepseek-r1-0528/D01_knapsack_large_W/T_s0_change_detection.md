Yes, this problem matches the well-known **0/1 Knapsack Problem**.  

### Key Differences in This Version:
1. **Constraint Scaling**  
   - **Classic Knapsack**: Typically solved with DP over weights (O(n·W) time/space), feasible for moderate `W` (e.g., thousands).  
   - **This Version**: `W` can be as large as \(10^9\), making weight-based DP infeasible. Instead, we use **value-based DP** (O(n·V) time/space), where \(V\) is the total value (max \(10^5\) here).  

2. **Value Limits**  
   - Item values \(v_i\) are bounded (1 ≤ \(v_i\) ≤ \(10^3\)), ensuring \(V\) is manageable (≤ \(100 \times 10^3 = 100,000\)).  

### Why Value-Based DP Works Here:
- **State Definition**: `dp[j]` = minimum weight to achieve value `j`.  
- **Update Rule**: For each item, update `dp[j]` from high to low values.  
- **Result**: Highest `j` where `dp[j] ≤ W`.  

This inversion exploits small \(V\) to handle large \(W\) efficiently.