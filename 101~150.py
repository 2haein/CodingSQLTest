# arr = []
# people = 0
# for _ in range(10):
#     a, b = map(int, input().split())
#     people -= a
#     people += b
#     arr.append(people)

# print(max(arr))

# 2592 대표값
# array = list(int(input()) for i in range(10))
# print(sum(array)//10)
# print(max(array, key = array.count))

# 2711번 오타맨 고창영
# t = int(input())
# for _ in range(t):
#     a, b = map(str, input().split())
#     a = int(a)
#     b_new = b[0:a-1]
#     b_new += b[a:]
#     print(b_new)

# 2953번 나는 요리사다
# result = 0
# resultIdx = 0
# for i in range(5):
#     arr = list(map(int, input().split()))
#     if result < sum(arr):
#         result = sum(arr)
#         resultIdx = i+1
        
# print(resultIdx, result)

# 1292번 쉽게 푸는 문제
# a, b = map(int, input().split())
# arr = list()
# for i in range(1, b+1):
#     for j in range(i):
#         arr.append(i)
# result = 0 
# for i in range(a-1, b):
#     result += arr[i]
# print(result)

# 3460번 이진수
# for _ in range(int(input())):
#     a = bin(int(input()))[2:]
#     for id, val in enumerate(a[::-1]):
#         if val == '1':
#             print(id, end= ' ')

# 5054번 주차의 신
# for _ in range(int(input())):
#     input()
#     l = sorted(list(map(int, input().split())))
#     print((l[-1]-l[0])*2)

# 2822번 점수 계산
# l = []
# for _ in range(8):
#     l.append(int(input()))
# l_sort = sorted(l, reverse=True)
# li = []
# for i in range(5):
#     li.append(l_sort[i])
# sum = 0
# idx = []
# for i in li:
#     sum+= i
#     idx.append(l.index(i))
# print(sum)
# idx_sorted = sorted(idx)
# for i in idx_sorted:
#     print(i+1, end=' ')

# 2750번 수 정렬하기
# l = []
# for _ in range(int(input())):
#     l.append(int(input()))
# l_sorted = sorted(l)
# for i in l_sorted:
#     print(i)

# 1037번 약수
# input(); l = map(int, input().split())
# l_sorted= sorted(l)
# print(l_sorted[0]*l_sorted[-1])

# 2587번 대표값2
# l = []
# for _ in range(5):
#     l.append(int(input()))
# l_sorted = sorted(l)
# print(sum(l_sorted)//5)
# print(l_sorted[2])
             
# 1427번 소트인사이드
# a = str(input())
# l = []
# for i in a:
#     l.append(i)
# l_sorted= sorted(l, reverse=True)
# for i in l_sorted:
#     print(i, end='')

# 2309번 일곱 난쟁이
# l = [int(input()) for _ in range(9)]

# total = sum(l)
# l_sorted = sorted(l)

# for i in range(9):
#     for j in range(i+1, 9):
#         if 100 == total - (l[i]+ l[j]):
#             l_sorted.remove(l[i])
#             l_sorted.remove(l[j])
            
#             for i in range(len(l_sorted)):
#                 print(l_sorted[i])
#             break
#     if len(l_sorted)<9:
#         break

# 9076번 점수 집계
# t = int(input())
# for i in range(t):
#     l = list(map(int, input().split()))
#     l.remove(max(l))
#     l.remove(min(l))
#     if max(l) - min(l) >=4:
#         print('KIN')
#     else:
#         print(sum(l))

# 2693번 N번째 큰 수
# for _ in range(int(input())):
#     l = list(map(int, input().split()))
#     for _ in range(2):
#         l.remove(max(l))
#     print(max(l))

# 5176번 대회자리
# case = int(input())
# for _ in range(case):
#     p, m = map(int, input().split())
#     l = [0] * (m+1)
#     count = 0
    
#     for _ in range(p):
#         value = int(input())
#         if l[value] == 0:
#             l[value] = 1
#         else:
#             count += 1
    
#     print(count)
    
# 5800번 성적 통계
# for j in range(int(input())):
#     l = list(map(int, input().split()))
#     num = l[0]
#     del l[0]
#     max1 = max(l)
#     min1 = min(l)
#     l = sorted(l, reverse = True)
#     diff = []
#     print(f'Class {j+1}')
#     for i in range(len(l) - 1):
#         diff.append(l[i]- l[i+1])
#     print(f'Max {max1}, Min {min1}, Largest gap {max(diff)}')

# 5576번 콘테스트
# l1 = []; l2 = []
# for _ in range(10):
#     l1.append(int(input()))
# for _ in range(10):
#     l2.append(int(input()))
# l1 = sorted(l1, reverse=True)
# temp = []
# temp.append(l1[0])
# temp.append(l1[1])
# temp.append(l1[2])
# print(sum(temp), end=' ')
# l2 = sorted(l2, reverse=True)
# temp = []
# temp.append(l2[0])
# temp.append(l2[1])
# temp.append(l2[2])
# print(sum(temp))

# 10953번 A+B-6
# for _ in range(int(input())):
#     a, b = map(int, input().split(','))
#     print(a+b)

# 2902번 KMP는 왜 KMP일까?
# l = list(map(str, input().split('-')))
# for i in l:
#     print(i[0], end='')

# 1357번 뒤집힌 덧셈
# a, b = map(str, (input().split()))
# s = str(int(a[::-1])+ int(b[::-1]))
# print(int(s[::-1]))

# 10821번 정수의 개수
# s = list(map(int, input().split(',')))
# print(len(s))

# 5218번 알파벳 거리
# for _ in range(int(input())):
#     a, b = input().split()
#     l = []
#     for i in range(len(a)):
#         if ord(a[i])>ord(b[i]):
#             l.append(26+ord(b[i])-ord(a[i]))
#         else:
#             l.append(ord(b[i])- ord(a[i]))
#     print('Distances:',*l)

# 11170번 0의 개수
# for _ in range(int(input())):
#     count = 0
#     n,m = map(int, input().split())
#     for i in range(n, m+1):
#         s = str(i)
#         count += s.count('0')
#     print(count)

# 11655번 ROT13
# s = input()
# result = ''
# for i in s:
#     if 'a' <= i <= 'z':
#         result += chr((ord(i)+13) if i<='m' else ord(i)-13)
#     elif 'A' <= i <= 'Z':
#         result += chr((ord(i)+13) if i<='M' else ord(i)-13)
#     else:
#         result += i
# print(result)

# 1676번 팩토리얼 0의 개수
# a = int(input())
# total = 1
# for i in range(a):
#     total *= (i+1)
# index = len(str(total))
# count = 0
# while str(total)[index-1] == '0':
#     count += 1
#     index -= 1
# print(count)
    
     