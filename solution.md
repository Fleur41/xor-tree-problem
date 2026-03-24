# Solution Explanation 
 
## Key Observation 
For any node u, the XOR of its subtree satisfies: 
subtree_xor[u] = value[u] XOR (XOR of subtree_xor[v] for all children v) 
 
## Algorithm 
1. Process nodes bottom-up 
2. Calculate required value for each node 
3. Count operations top-down 
 
## Complexity 
- Time: O(n log MAX) 
- Space: O(n) 
