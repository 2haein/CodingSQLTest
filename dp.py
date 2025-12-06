# 24416번 알고리즘 수업 - 피보나치 수 1
# def fib(n):
#     if n==1 or n==2:
#         return 1
#     else: return fib(n-1)+fib(n-2)
# f = list()
# f = [0 for _ in range(41)]

# def fib_dp(n):
#     global cnt2
#     f[1],f[2] = 1,1
#     for i in range(3, n+1):
#         cnt2+=1
#         f[i] = f[i-1]+ f[i-2]
#     return cnt2
# n = int(input())
# cnt1, cnt2 = 0, 0
# print(fib(n), fib_dp(n))

# 11049번 행렬 곱셈 순서
# case = int(input())
# matrix = []
# for _ in range(case):
#     matrix.append(list(map(int, input().split())))
# dp = [[0 for _ in range(case)] for _ in range(case)]

# for i in range(1, case):
#     for j in range(0, case -i):
#         if i==1:
#             dp[j][j+i] = matrix[j][0]*matrix[j][1]*matrix[j+i][1]
#             continue
        
#         dp[j][j+i] = 2**32
#         for k in range(j, j+i):
#             dp[j][j+i] = min(dp[j][j+i], dp[j][k]+ dp[k+1][j+i]+(matrix[j][0]*matrix[k][1]*matrix[j+i][1]))

# print(dp[0][case-1])

# 15724번 주지수
# import sys
# input = sys.stdin.readline

# n, m = map(int, input().split())
# arr = [list(map(int, input().split())) for _ in range(n)]

# dp = [[0]*(m+1) for _ in range(n+1)]
# for i in range(1, n+1):
#     for j in range(1, m+1):
#         dp[i][j] = arr[i-1][j-1] + dp[i-1][j] + dp[i][j-1] - dp[i-1][j-1]

# for _ in range(int(input())):
#     a,b,c,d = map(int, input().split())
#     print(dp[c][d] - dp[a-1][d] - dp[c][b-1] + dp[a-1][b-1])

# 9084번 동전
# import sys
# input = sys.stdin.readline

# for _ in range(int(input())):
#     int(input())
#     coins = list(map(int, input().split()))
#     m = int(input())
#     dp = [0]*(m+1)
#     dp[0] = 1
    
#     for coin in coins:
#         for i in range(m+1):
#             if i>= coin:
#                 dp[i] += dp[i-coin]
#     print(dp[m])


from collections import deque

d = deque()
d.appendleft((1,3))
x= d.popleft()
print(x)
# print(d.popleft())
