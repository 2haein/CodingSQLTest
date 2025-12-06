# 10026번 적록색약
# import sys
# input = sys.stdin.readline
# sys.setrecursionlimit(1000000)

# def dfs(y, x):
#     temp = graph[y][x]
#     visited[y][x] = True
#     for i in range(4):
#         nx = x + dx[i]
#         ny = y + dy[i]
#         if 0<=nx<n and 0<=ny<n and graph[ny][nx]== temp and visited[ny][nx]== False:
#             dfs(ny, nx)

# dx = [1,-1,0,0]
# dy = [0,0,1,-1]
# n = int(input())
# # 주의하기 - 모든 문자열을 각각 한 문자씩 나누기위해서 input().rstrip() => (\n지우기 위해)을 사용
# graph = []
# # for _ in range(n):
#     # graph.append(list(map(str, input().split())))
# graph = [list(input().rstrip()) for _ in range(n)]
# print(graph)

# visited = [[False]*n for _ in range(n)]

# answer = 0
# answer2 = 0
# for i in range(n):
#     for j in range(n):
#         if visited[i][j] == False:
#             dfs(i,j)
#             answer += 1

# visited = [[False]*n for _ in range(n)]
# for i in range(n):
#     for j in range(n):
#         if graph[i][j] == 'R':
#             graph[i][j]= 'G'
            
# for i in range(n):
#     for j in range(n):
#         if visited[i][j] == False:
#             dfs(i,j)
#             answer2 += 1

# print(answer, answer2)

# 2644번 촌수계산
# import sys
# sys.setrecursionlimit(300000)

# def dfs(node):
#     for n in graph[node]:
#         if check[n] == 0:
#             check[n] = check[node]+1
#             dfs(n)

# n= int(input())
# graph = [[] for _ in range(n+1)]
# s, e = map(int, input().split())
# for _ in range(int(input())):
#     u, v = map(int, input().split())
#     graph[u].append(v)
#     graph[v].append(u)
# check = [0]*(n+1)
# dfs(s)
# print(check[e] if check[e]>0 else -1)