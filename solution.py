import sys
sys.setrecursionlimit(300000)

def solve():
    input = sys.stdin.readline
    n = int(input())
    
    g = [[] for _ in range(n)]
    for _ in range(n-1):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        g[u].append(v)
        g[v].append(u)
    
    target = list(map(int, input().split()))
    
    parent = [-1] * n
    order = []
    stack = [0]
    
    while stack:
        u = stack.pop()
        order.append(u)
        for v in g[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            stack.append(v)
    
    need = [0] * n
    for u in reversed(order):
        child_xor = 0
        for v in g[u]:
            if v == parent[u]:
                continue
            child_xor ^= need[v]
        need[u] = target[u] ^ child_xor
    
    ans = 0
    for u in order:
        if need[u] != 0:
            ans += 1
            for v in g[u]:
                if v != parent[u]:
                    need[v] ^= need[u]
    
    print(ans)

if __name__ == "__main__":
    solve()