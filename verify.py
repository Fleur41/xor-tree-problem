# import sys 
# from itertools import product 
 
# def solve_verify(): 
#     n = int(input()) 
#     graph = [[] for _ in range(n)] 
#     edges = [] 
#     for _ in range(n-1): 
#         u, v = map(int, input().split()) 
#         u -= 1 
#         v -= 1 
#         graph[u].append(v) 
#         graph[v].append(u) 
#         edges.append((u, v)) 
 
#     target = list(map(int, input().split())) 
 
#     def compute_subtree_xor(values): 
#         def dfs(u, p): 
#             xor_sum = values[u] 
#             for v in graph[u]: 
#                 if v != p: 
#                     xor_sum = dfs(v, u) 
#             return xor_sum 
#         return [dfs(i, -1) for i in range(n)] 
 
#     min_ops = float('inf') 
 
#         values = [0] * n 
#         ops_count = 0 
#         for i in range(n): 
#             if mask   1: 
#                 ops_count += 1 
#                 values[i] = 1 
#         subtree_xors = compute_subtree_xor(values) 
#         if subtree_xors == target: 
#             min_ops = min(min_ops, ops_count) 
 
#     if min_ops == float('inf'): 
#         print(-1) 
#     else: 
#         print(min_ops) 
 
# if __name__ == "__main__": 
#     solve_verify() 
