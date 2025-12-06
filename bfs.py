# 1697번 숨바꼭질
# from collections import deque

# def bfs(n):
#     q = deque() # deque는 양쪽에서 입출력이 가능한 자료구조입니다.
#     q.append(n)
#     while q:
#         x = q.popleft()
#         if x == bro:
#             print(cost[x])
#             break
#         for nx in (x-1, x+1, x*2):
#             if 0<=nx<=100000 and not cost[nx]:
#                 cost[nx] = cost[x] +1
#                 q.append(nx)
            
# subin, bro = map(int, input().split())
# cost= [0]*(10**5+1)
# bfs(subin)

# 11724번 연결 요소의 개수
# import sys
# from collections import deque

# input = sys.stdin.readline

# def bfs(start):
#     q = deque([start])
#     visited[start] = True
#     while q:
#         node = q.popleft()
#         for i in graph[node]:
#             if not visited[i]:
#                 visited[i] = True
#                 q.append(i)


# N,M = map(int, input().split())
# graph = [[] for _ in range(N+1)]
# for _ in range(M):
#     a, b = map(int, input().split())
#     graph[a].append(b)
#     graph[b].append(a)
    
# visited = [False]*(N+1)
# answer = 0

# for i in range(1, N+1):
#     if not visited[i]:
#         if not graph[i]:
#             answer += 1
#             visited[i] = True
#         else:
#             answer += 1
#             bfs(i)

# print(answer)

# 14502번 연구소
# from collections import deque 
# import copy
# import sys
# input = sys.stdin.readline

# def createWall(cnt):
#     if cnt == 3:
#         bfs()
#         return
#     for i in range(N):
#         for j in range(M):
#             if graph[i][j] == 0:
#                 graph[i][j]=1
#                 createWall(cnt+1)
#                 graph[i][j]=0

# def bfs():
#     q = deque()
#     temp_graph = copy.deepcopy(graph)
#     for i in range(N):
#         for j in range(M):
#             if temp_graph[i][j] == 2:
#                 q.append((i, j))
#     while q:
#         x, y = q.popleft()
#         for i in range(4):
#             nx = x + dx[i]
#             ny = y + dy[i]
            
#             if nx<0 or nx>= N or ny <0 or ny >= M:
#                 continue
#             if temp_graph[nx][ny] == 0:
#                 temp_graph[nx][ny] = 2
#                 q.append((nx, ny))
                
#     global answer
#     count = 0
#     for i in range(N):
#         count += temp_graph[i].count(0)
        
#     answer = max(answer, count)

# N, M = map(int, input().split())
# graph= list()
# dx = [1,0,-1,0]
# dy = [0,1,0,-1]
# for _ in range(N):
#     graph.append(list(map(int, input().split())))
    
# answer = 0
# createWall(0)
# print(answer)

# 4963번 섬의 개수 (BFS)
# from collections import deque

# def bfs(y, x):
#     graph[y][x] =0
#     q = deque()
#     q.append((y,x))
#     while q:
#         y, x = q.popleft()
#         for i in range(8):
#             nx = x + dx[i]
#             ny = y + dy[i]
#             if nx <0 or nx >=w or ny <0 or ny>=h:
#                 continue
#             elif graph[ny][nx] == 1:
#                 graph[ny][nx] = 0
#                 q.append((ny, nx))
                
# dx = [1, -1, 0, 0, 1, -1, 1, -1]
# dy = [0, 0, 1, -1, -1, 1, 1, -1]      
# while True:
#     w, h = map(int, input().split())
#     if w == 0 and h == 0:
#         break
#     graph = list()
#     answer = 0
#     for _ in range(h):
#         graph.append(list(map(int, input().split())))

#     for i in range(h):
#         for j in range(w):
#             if graph[i][j] == 1:
#                 bfs(i,j)
#                 answer+=1
#     print(answer)

# # 4963번 섬의 개수 (DFS)
# import sys
# input = sys.stdin.readline
# sys.setrecursionlimit(10000)

# dx = [1, -1, 0, 0, 1, -1, 1, -1]
# dy = [0, 0, 1, -1, -1, 1, 1, -1] 

# def dfs(y, x):
#     graph[y][x] = 0
#     for i in range(8):
#         nx = x + dx[i]
#         ny = y + dy[i]
#         if 0<=nx<w and 0<=ny<h and graph[ny][nx] == 1:
#             dfs(ny,nx)
         
# while True:
#     w, h = map(int, input().split())
#     if w == 0 and h == 0:
#         break
#     graph = []
#     answer = 0
#     for _ in range(h):
#         graph.append(list(map(int, input().split())))
#     for i in range(h):
#         for j in range(w):
#             if graph[i][j] == 1:
#                 dfs(i, j)
#                 answer +=1
    
#     print(answer)


# 5547번 일루미네이션
# 풀이
# 1. 가로, 세로의 양폭을 하나씩 늘려준다. 즉, 흰색 영역으로 전 영역을 둘러싼다.
# 2. 왼쪽 상단 좌표 (0,0)에서 시작하여 bfs탐색을 하며 회색 영역을 만나면 count를 1 올려준다.
# 3. 짝수줄, 홀수줄에 따라서 좌표의 값이 달라지니 짝수, 홀수줄을 구분하여 좌표 설정을 해준다.
# 4. bfs를 돌게 되면, 한 정육각형 영역이 건물과 닿아있는 선부분만 count에 들어가므로 중복없이 외부 벽면 길이의 합을 도출할 수 있다.

# from collections import deque
# from sys import stdin

# input = stdin.readline
# w, h = map(int, input().split())
# graph = [[0 for _ in range(w+2)] for _ in range(h+2)]
# for i in range(1, h+1):
#     graph[i][1:w+1] = map(int, input().split())
    
# dx = [[1,0,-1,-1,-1,0], [1,1,0,-1,0,1]] # 짝수, 홀수 구분하여 좌표 6방향 설정
# dy = [0,1,1,0,-1,-1] # y축 방향 좌, 상, 상, 우, 하, 하 => 정육각형 6방향 설정

# def bfs(y,x):
#     queue = deque()
#     queue.append((y,x))
#     visited = [[False for _ in range(w+2)] for _ in range(h+2)]
#     visited[y][x] = True
#     count = 0
#     while queue:
#         y, x = queue.popleft()
        
#         for i in range(6):
#             yy = y + dy[i]
#             xx = x + dx[y%2][i]
#             if 0<=yy <h+2 and 0<=xx<w+2:
#                 if graph[yy][xx] == 0 and not visited[yy][xx]:
#                     queue.append((yy, xx))
#                     visited[yy][xx] = True
#                 elif graph[yy][xx] == 1:
#                     count += 1
#     return count

# print(bfs(0,0))

# 2468번 안전 영역
# from collections import deque


# n= int(input())
# graph = []
# maxNum = 0

# for i in range(n):
#     graph.append(list(map(int, input().split())))
#     for j in range(n):
#         if graph[i][j] > maxNum:
#             maxNum = graph[i][j]
            
# dx = [0,0,1,-1]
# dy = [1,-1,0,0]
# def bfs(a,b,value, visited):
#     q = deque()
#     q.append((a,b))
#     visited[a][b] = 1
    
#     while q:
#         x, y = q.popleft()
#         for i in range(4):
#             nx = x + dx[i]
#             ny = y + dy[i]
#             if 0<=nx<n and 0<=ny<n:
#                 if graph[nx][ny] > value and visited[nx][ny] == 0:
#                     visited[nx][ny] = 1
#                     q.append((nx, ny))

# result = 0
# for i in range(maxNum):
#     visited = [[0]*n for _ in range(n)]
#     cnt = 0
    
#     for j in range(n):
#         for k in range(n):
#             if graph[j][k] > i and visited[j][k] ==0:
#                 bfs(j,k,i, visited)
#                 cnt +=1
    
#     if result <cnt:
#         result = cnt
        
# print(result)
                
# 7562번 나이트의 이동
# from collections import deque
# import sys
# input = sys.stdin.readline

# dx = [-1, 1, 2, 2, 1, -1, -2, -2]
# dy = [2, 2, 1, -1, -2, -2, -1, 1]

# def bfs():

#     q = deque()
#     q.append((x1, y1))
#     while q:
#         x, y = q.popleft()
#         if x == x2 and y== y2:
#             return matrix[x][y] -1
#         for i in range(8):
#             nx = x + dx[i]
#             ny = y + dy[i]
#             if 0<=nx<l and 0<=ny<l and matrix[nx][ny] == 0:
#                 matrix[nx][ny] = matrix[x][y] +1
#                 q.append((nx, ny))

# for _ in range(int(input())):
#     l = int(input())
#     x1, y1 = map(int, input().split())
#     x2, y2 = map(int, input().split())
#     matrix = [[0]*l for _ in range(l)]
#     matrix[x1][y1] = 1
#     print(bfs())

# 2206번 벽 부수고 이동하기
# from collections import deque

# n,m = map(int, input().split())
# graph = []

# visited = [[[0]*2 for _ in range(m)] for _ in range(n)]
# visited[0][0][0] = 1

# for i in range(n):
#     graph.append(list(map(int, input())))

# dx = [0,0,1,-1]
# dy = [1,-1,0,0]

# def bfs(x, y, z):
#     queue = deque()
#     queue.append((x,y,z))
    
#     while queue:
#         a,b,c = queue.popleft()
#         if a== n-1 and b== m-1:
#             return visited[a][b][c]
#         for i in range(4):
#             nx = a + dx[i]
#             ny = b + dy[i]
#             if nx<0 or nx >=n or ny <0 or ny >= m:
#                 continue
#             if graph[nx][ny] == 1 and c == 0:
#                 visited[nx][ny][1] = visited[a][b][c] + 1
#                 queue.append((nx,ny,1))
#             elif graph[nx][ny] == 0 and visited[nx][ny][c] == 0:
#                 visited[nx][ny][c] = visited[a][b][c] +1
#                 queue.append((nx, ny, c))
#     return -1

# print(bfs(0,0,0))

# 11725번 트리의 부모 찾기
# import sys
# input = sys.stdin.readline
# from collections import deque

# n = int(input())
# graph = [[] for i in range(n+1)]
# for _ in range(n-1):
#     a, b = map(int, input().split())
#     graph[a].append(b)
#     graph[b].append(a)

# queue = deque()
# queue.append(1)

# ans = [0]*(n+1)

# def bfs():
#     while queue:
#         index = queue.popleft()
#         for i in graph[index]:
#             if ans[i] == 0:
#                 ans[i] = index
#                 queue.append(i)

# bfs()

# result = ans[2:]
# for x in result:
#     print(x)

# 2583번 영역 구하기
# from collections import deque

# m, n, k = map(int, input().split()) # m은 세로길이, n은 가로길이
# s = [[0]*n for i in range(m)]
# dx = [0,0,-1,1]
# dy = [-1,1,0,0]
# l = []

# 해당 2차원 배열에 직사각형이 존재 시 배열값을 1로 채우기
# for i in range(k):
#     x1,y1,x2,y2 = map(int, input().split())
#     for j in range(y1,y2):
#         for z in range(x1,x2):
#             s[j][z] = 1
            
# def bfs(i, j):
#     q = deque()
#     q.append((i,j))
#     cnt = 1
#     while q:
#         y, x = q.popleft()
#         for i in range(4):
#             nx = x+dx[i]
#             ny = y+dy[i]
#             if 0<=ny<m and 0<=nx<n and s[ny][nx] == 0:
#                 s[ny][nx] =1
#                 q.append((ny,nx))
#                 cnt += 1
#     return cnt

# for i in range(m):
#     for j in range(n):
#         if s[i][j] == 0:
#             s[i][j] =1
#             l.append(bfs(i,j))
# print(len(l))
# print(*sorted(l))
            
# 16236번 아기 상어
# from collections import deque
# import sys
# input = sys.stdin.readline

# n = int(input())
# graph = []
# for _ in range(n):
#     graph.append(list(map(int, input().split())))

# dx=[0,0,1,-1]
# dy=[1,-1,0,0]
# cnt = 0; size =2
# x,y = 0,0
# for i in range(n):
#     for j in range(n):
#         if graph[i][j] == 9:
#             x=i; y=j
#             break


# def bfs(a, b, size):
#     distance = [[0]*n for _ in range(n)]
#     visited = [[0]*n for _ in range(n)]
#     q = deque()
#     q.append((a,b))
#     visited[a][b] = 1
#     temp = []
#     while q:
#         x, y = q.popleft()
#         for i in range(4):
#             nx = x + dx[i]
#             ny = y + dy[i]
#             if 0<=nx<n and 0<=ny<n and visited[nx][ny] == 0:
#                 if graph[nx][ny] <= size:
#                     q.append((nx, ny))
#                     visited[nx][ny] = 1
#                     distance[nx][ny] = distance[x][y] +1
#                     if 0<graph[nx][ny] <size:
#                         temp.append((nx,ny,distance[nx][ny]))
    
#     return sorted(temp, key=lambda x:(x[2], x[0], x[1]))

# result = 0
# while 1:
#     shark = bfs(x,y,size)
#     if len(shark) == 0:
#         break
    
#     nx,ny,dist = shark.pop(0)
#     result += dist
#     graph[x][y], graph[nx][ny] = 0,0
#     x,y = nx, ny
#     cnt += 1
#     if cnt == size:
#         size+=1
#         cnt = 0
        
# print(result)
            
# # 13460번 구슬 탈출 2

# n, m = map(int, input().split())
# board = [list(input().rstrip()) for _ in range(n)]
# dx = [-1, 1, 0, 0]
# dy = [0, 0, -1, 1]
# queue = []
# visited = [[[[False] * m for _ in range(n)] for _ in range(m)] for _ in range(n)]

# def pos_init():
#     rx, ry, bx, by = 0, 0, 0, 0
#     for i in range(n):
#         for j in range(m):
#             if board[i][j] == 'R':
#                 rx, ry = i, j
#             elif board[i][j] == 'B':
#                 bx, by = i, j
                
#     queue.append((rx, ry, bx, by, 1))
#     visited[rx][ry][bx][by] = True
    
# def move(x, y, dx, dy):
#     cnt = 0
#     while board[x+dx][y+dy] != '#' and board[x][y] != 'O':
#         x += dx
#         y += dy
#         cnt += 1
#     return x, y, cnt

# def solve():
#     pos_init()
#     while queue:
#         rx, ry, bx, by, depth = queue.pop(0)
#         if depth > 10:
#             break
#         for i in range(4):
#             nrx, nry, rcnt = move(rx, ry, dx[i], dy[i])
#             nbx, nby, bcnt = move(bx, by, dx[i], dy[i])
#             if board[nbx][nby] != 'O':
#                 if board[nrx][nry] == 'O':
#                     print(depth)
#                     return
#                 if nrx == nbx and nry == nby:
#                     if rcnt > bcnt:
#                         nrx -= dx[i]
#                         nry -= dy[i]
#                     else:
#                         nbx -= dx[i]
#                         nby -= dy[i]
#                 if not visited[nrx][nry][nbx][nby]:
#                     visited[nrx][nry][nbx][nby] = True
#                     queue.append((nrx, nry, nbx, nby, depth+1))
#     print(-1)
#
# solve()


# 12100번 2048 (Easy)
# from copy import deepcopy

# n= int(input())
# graph = []
# for i in range(n):
#     graph.append(list(map(int, input().split())))

# def move(board, dir):
#     if dir == 0:    # 동
#         for i in range(n):
#             top = n-1
#             for j in range(n-2, -1, -1):
#                 if board[i][j]:
#                     tmp = board[i][j]
#                     board[i][j] = 0
#                     if board[i][top] == 0:
#                         board[i][top] = tmp
#                     elif board[i][top] == tmp:
#                         board[i][top] = tmp * 2
#                         top -= 1
#                     else:
#                         top -= 1
#                         board[i][top] = tmp
#     elif dir == 1:  # 서
#         for i in range(n):
#             top = 0
#             for j in range(1, n):
#                 if board[i][j]:
#                     tmp = board[i][j]
#                     board[i][j] = 0
#                     if board[i][top] == 0:
#                         board[i][top] = tmp
#                     elif board[i][top] == tmp:
#                         board[i][top] = tmp * 2
#                         top += 1
#                     else:
#                         top += 1
#                         board[i][top] = tmp
#     elif dir == 2:  # 남
#         for j in range(n):
#             top = n - 1
#             for i in range(n - 2, -1, -1):
#                 if board[i][j]:
#                     tmp = board[i][j]
#                     board[i][j] = 0
#                     if board[top][j] == 0:
#                         board[top][j] = tmp
#                     elif board[top][j] == tmp:
#                         board[top][j] = tmp * 2
#                         top -= 1
#                     else:
#                         top -= 1
#                         board[top][j] = tmp   
#     else:   # 북
#         for j in range(n):
#             top = 0
#             for i in range(1, n):
#                 if board[i][j]:
#                     tmp = board[i][j]
#                     board[i][j] = 0
#                     if board[top][j] == 0:
#                         board[top][j] = tmp
#                     elif board[top][j] == tmp:
#                         board[top][j] = tmp * 2
#                         top += 1
#                     else:
#                         top += 1
#                         board[top][j] = tmp

#     return board

# def dfs(board, cnt):
#     global ans
#     if cnt == 5:
#         for i in range(n):
#             for j in range(n):
#                 ans = max(ans, board[i][j])
#         return
    
#     for i in range(4):
#         tmp_board = move(deepcopy(board), i)
#         dfs(tmp_board, cnt+1)

# ans = 0 
# dfs(graph, 0)
# print(ans)
                    
                    
# 1389번 케빈 베이컨의 6단계 법칙
import sys
from collections import deque

input = sys.stdin.readline

def bfs(v):
    queue = deque([v])
    visited[v] = 1
    
    while queue:
        x = queue.popleft()
        
        for i in graph[x]:
            if not visited[i]:
                visited[i] = visited[x] + 1
                queue.append(i)

n, m = map(int, input().split())
graph = [[] for _ in range(n+1)]
for i in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

res = []

for i in range(1, n+1):
    visited = [0] * (n+1)
    bfs(i)
    res.append(sum(visited))

print(res.index(min(res)) + 1)