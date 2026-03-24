# XOR Tree Reconstruction 
 
You are given a tree with **n** nodes (numbered 1 to n) rooted at node 1. Each node initially has value 0. You are given array **target[1..n]** where target[i] is the desired XOR of subtree rooted at i. 
 
In one operation: 
- Select any node u and integer x (0 = x < 220) 
- Add x to node u's value (XOR operation: new = old XOR x) 
 
After operations, for each node i, XOR of all values in its subtree must equal target[i]. 
 
Find **minimum operations** or -1 if impossible. 
 
## Input 
- First line: n (1 = n = 2ž105) 
- Next n-1 lines: u, v (edges) 
- Last line: n integers target[1..n] (0 = target[i] < 220) 
 
## Output 
- Minimum operations, or -1 
 
## Example 
Input: 
5 
1 2 
1 3 
2 4 
2 5 
3 1 2 4 6 
 
Output: 
3 
 
## Constraints 
- Time: 2 seconds 
- Memory: 256 MB 
