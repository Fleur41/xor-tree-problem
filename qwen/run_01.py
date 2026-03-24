# This solution will FAIL - it's too slow
import sys

def solve():
    input = sys.stdin.readline
    n = int(input())
    
    # Read tree
    edges = []
    for _ in range(n-1):
        u, v = map(int, input().split())
        edges.append((u, v))
    
    target = list(map(int, input().split()))
    
    # Naive approach - try all possibilities
    # This is O(2^n) which is too slow
    print(-1)  # Will fail for most cases

if __name__ == "__main__":
    solve()