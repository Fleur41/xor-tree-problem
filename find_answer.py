import sys
from itertools import combinations

def brute_force():
    # Read input
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    it = iter(data)
    n = int(next(it))
    
    graph = [[] for _ in range(n)]
    edges = []
    for _ in range(n-1):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        graph[u].append(v)
        graph[v].append(u)
        edges.append((u, v))
    
    target = [int(next(it)) for _ in range(n)]
    
    def compute_subtree_xor(values):
        def dfs(u, p):
            res = values[u]
            for v in graph[u]:
                if v != p:
                    res ^= dfs(v, u)
            return res
        return [dfs(i, -1) for i in range(n)]
    
    # For n <= 7, we can brute force operations
    min_ops = n + 1
    
    # Try all subsets of nodes to operate on
    for k in range(n + 1):
        for nodes in combinations(range(n), k):
            # Try all possible XOR values (simplified to 1 for now)
            values = [0] * n
            for node in nodes:
                values[node] = 1
            
            if compute_subtree_xor(values) == target:
                min_ops = min(min_ops, k)
                break
    
    if min_ops <= n:
        print(f"Minimum operations: {min_ops}")
    else:
        print("No solution found")

if __name__ == "__main__":
    brute_force()