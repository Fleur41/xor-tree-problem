# This solution will FAIL - incomplete
import sys

def solve():
    input = sys.stdin.readline
    n = int(input())
    
    # Build tree
    graph = [[] for _ in range(n)]
    for _ in range(n-1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        graph[u].append(v)
        graph[v].append(u)
    
    target = list(map(int, input().split()))
    
    # Incomplete DP - misses cases
    def dfs(u, p):
        total = target[u]
        for v in graph[u]:
            if v != p:
                total ^= dfs(v, u)
        return total
    
    dfs(0, -1)
    print(0)  # Always says 0 operations

if __name__ == "__main__":
    solve()