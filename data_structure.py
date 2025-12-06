# 1158번 요세푸스 문제
# N, K = map(int, input().split())

# arr = [i for i in range(1, N+1)]
# answer = [] # 요세푸스 순열 넣는 배열 값
# index = 0 # 현재 제거되어 요세푸스에 들어간 기존 배열 인덱스 값

# for t in range(N):
#     index += K-1
#     if index >= len(arr):
#         index = index%len(arr)
    
#     answer.append(str(arr.pop(index)))

# print("<", ", ".join(answer), ">", sep="")
    
# 10866번 덱
# from collections import deque
# import sys

# n = int(input())
# q = deque()

# for i in range(n):
#     a = sys.stdin.readline().split()
#     if a[0] == "push_front":
#         q.appendleft(a[1])        
#     elif a[0] == "push_back":
#         q.append(a[1])
#     elif a[0] == "pop_front":
#         if q:
#             print(q[0])
#             q.popleft()
#         else:
#             print(-1)
#     elif a[0] == "pop_back":
#         if q:
#             print(q[len(q)-1])    
#             q.pop()
#         else:
#             print(-1)
#     elif a[0] == "size":
#         print(len(q))
#     elif a[0] == "empty":
#         if len(q) == 0:
#             print(1)
#         else: print(0)
#     elif a[0] == "front":
#         if q:
#             print(q[0])
#         else:
#             print(-1)
#     elif a[0] == "back":
#         if q:
#             print(q[len(q)-1])
#         else:
#             print(-1)

# 1935번 후위 표기식2
# n = int(input())
# exp = input()
# alpha = [0]*n

# for i in range(n):
#     alpha[i] = int(input())
    
# stack = []

# for i in exp:
#     if 'A' <= i <= 'Z':
#         stack.append(alpha[ord(i) - ord('A')])
#     else:
#         temp2 = stack.pop()
#         temp1 = stack.pop()

#         if i== '+':
#             stack.append(temp1 + temp2)
#         elif i== '-':
#             stack.append(temp1 - temp2)
#         elif i== '*':
#             stack.append(temp1 * temp2)
#         elif i== '/':
#             stack.append(temp1 / temp2)

# print('%.2f'%stack[0])


# 1918번 후위 표기식
# exp = list(input())
# stack = []
# res = ''
# for i in exp:
#     if i.isalpha():
#         res += i
#     else:
#         if i == '(':
#             stack.append(i)
#         elif i == '*' or i == '/':
#             while stack and (stack[-1] == "*" or stack[-1] =='/'):
#                 res += stack.pop()
#             stack.append(i)
#         elif i == '+' or i == '-':
#             while stack and stack[-1] != '(':
#                 res += stack.pop()
#             stack.append(i)
#         elif i == ')':
#             while stack and stack[-1] != '(':
#                 res += stack.pop()
#             stack.pop()
# while stack:
#     res+= stack.pop()
# print(res)
        