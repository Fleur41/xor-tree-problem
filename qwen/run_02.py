# This solution will FAIL - wrong logic
import sys

def solve():
    input = sys.stdin.readline
    n = int(input())
    
    for _ in range(n-1):
        input()  # Skip edges
    
    target = list(map(int, input().split()))
    
    # Wrong: just counts non-zero targets
    count = sum(1 for x in target if x != 0)
    print(count)  # This is incorrect

if __name__ == "__main__":
    solve()