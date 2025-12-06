# def find_parent(parent, x):
#     if parent[x] != x:
#         parent[x] = find_parent(parent, parent[x])
#     return parent[x]

# def union_parent(parent, a,b):
#     a = find_parent(parent, a)
#     b = find_parent(parent, b)
#     if a<b:
#         parent[b] = a
#     else:
#         parent[a] = b

# v, e = map(int, input().split())
# parent = [0] * (v+1)

# for i in range(1, v+1):
#     parent[i] = i

# cycle = False

# for i in range(e):
#     a, b = map(int, input().split())
#     if find_parent(parent, a ) == find_parent(parent, b):
#         cycle = True
#         break
#     else:
#         union_parent(parent, a, b)

# if cycle:
#     print("싸이클이 발생")
# else:
#     print("사이클이 발생 x")


# from collections import deque
# import copy

# v = int(input())
# indegree = [0] * (v+1)
# graph = [[] for i in range(v+1)]
# time = [0] * (v+1)
# for i in range(1, v+1):
#     data = list(map(int, input().split()))
#     time[i] = data[0]
#     for x in data[1:-1]:
#         indegree[i] += 1
#         graph[x].append(i)

# def topology_sort():
#     result = copy.deepcopy(time)
#     q = deque()
    
#     for i in range(1, v+1):
#         if indegree[i] == 0:
#             q.append(i)
    
#     while q:
#         now = q.popleft()
#         for i in graph[now]:
#             result[i] = max(result[i], result[now] + time[i])
#             indegree[i] -= 1
#             if indegree[i] == 0:
#                 q.append(i)
                
#     for i in range(1, v+1):
#         print(result[i])

# topology_sort()
    
# data = [10, -1, -2, -3]
# print(data[1:-1])

# for i in range(1, v+1):
#     data= list(map(int, input().split()))
#     time[i] = data[0]
#     for x in data[1:-1]:
#         indegree[i] += 1
#         graph[x].append(i)

# def topology():
#     result = copy.deepcopy(time)
#     q = deque()
    
#     for i in range(1, v+1):
#         if indegree[i] == 0:
#             q.append(i)
            
#     while q:
#         now = q.popleft()
#         for i in graph[now]:
#             result[i] = max(result[i], result[now] + time[i])
#             indegree[i] -= 1
#             if indegree[i] == 0:
#                 q.append(i)
                
#     for i in range(1, v+1):
#         print(result[i])

