# 1977 완전제곱수
# a = int(input())
# b = int(input())
# index = 1
# tempList = list()

# while True:
#     if a<= index**2 and index**2 <=b:
#          tempList.append(index**2)
#     elif index**2 >b:
#         break
#     index+=1
    
# if tempList == []:    
#     print(-1)
    
# else:
#     print(sum(tempList))
#     print(tempList[0])

# 11098 첼시를 도와줘!
# case = int(input())
# for _ in range(case):
#     ans = 0
#     a = int(input())
#     tempList = dict()
#     for i in range(a):
#         a, b = map(str, input().split())
#         tempList[a] = b
#     for i in tempList.keys():
#         if ans < int(i):
#             ans = int(i)
#     print(tempList[str(ans)])  
        
# 5635 생일
# case = int(input())
# temp = []
# for _ in range(case):
#     a,b,c,d = map(str, input().split())
#     b,c,d = map(int, (b,c,d))
#     temp.append((d,c,b,a))
# temp.sort()
# print(temp[-1][3])
# print(temp[0][3])
    
# 1408 24
# h1, m1, s1 = map(int, input().split(':'))
# h2, m2, s2 = map(int, input().split(':'))
# t = (h2 - h1)*3600 + (m2 - m1)*60 + (s2 - s1)
# if t <0:
#     t += 3600*24
# h3 = t/3600
# t %= 3600
# m3 = t/60
# t %= 60
# s3 = t
# print("%02d:%02d:%02d" % (h3,m3,s3))

# 2440 별 찍기 -3
# a = int(input())
# while a>0:
#     print('*'*a)
#     a-=1

# 2441 별 찍기 -4
# a = int(input())
# temp = a 
# while a>0:
#     print(' '*(temp -a), end= "")
#     print('*'*a)
#     a-=1
    
# 2609 최대공약수와 최소공배수
# a,b = map(int, input().split())
# def gcd(x, y):
#     if y == 0:
#         return x
#     else:
#         return gcd(y, x%y)
    
# result = gcd(a,b)
# print(result)
# print(int((a*b)//result))
    
# 10984 내 학점을 구해줘
# case = int(input())
# for _ in range(case):
#     a = int(input())
#     total_credit = 0
#     total_score = 0
#     for i in range(a):
#         a,b = map(float, input().split())
#         total_credit += a
#         total_score += b*a
#     print(int(total_credit), "%.1f" % (total_score/total_credit))

# 10833 사과
# case = int(input())
# result = 0
# for _ in range(case):
#     a,b = map(int, input().split())
#     temp = b//a  # 각각 학생들에게 나눠주는 사과 수
#     result += b - (a*temp)
# print(result)
    
# 2442 별 찍기 - 5
# a = int(input())
# temp = 1
# while True:
#     a-=1
#     print(' '*a, end='')
#     print('*'*(temp*2-1))
#     temp+=1
#     if a ==0:
#         break

# 2443 별 찍기 - 6
# a = int(input())
# temp = 0
# while True:
#     print(' '*temp,'*'*(2*a-1), sep='')
#     temp+=1
#     a-=1
#     if a==0:
#         break
    
# 2444 별 찍기 - 7
# a = int(input())
# temp = 0
# while True:
#     print(' '*(a-1), '*'*(2*temp+1), sep='')
#     temp+=1
#     a-=1
#     if a==0:
#         break
# while True:
#     print(' '*(a+1), '*'*(2*(temp-2)+1), sep = '')
#     temp-=1
#     a+=1
#     if temp==0:
#         break

# 2523 별 찍기 -13
# a= int(input())
# temp = 1
# while True:
#     print('*'*(temp))
#     temp+=1
#     if temp == a+1:
#         temp -=2
#         while temp != 0:
#             print('*'*(temp))
#             temp-=1
#         break
    
# 9325 얼마?
# case = int(input())
# for _ in range(case):
#     result = int(input())
#     a = int(input())
#     for _ in range(a):
#         count, value = map(int, input().split())
#         result += count*value
#     print(result)
        
# 2446 별 찍기 - 9
# a = int(input())
# for i in range(a):
#     print(" "*i + "*"*((a-i)*2-1))
# for i in range(a-2, -1, -1):
#     print(" "*i + "*"*((a-i)*2-1))
    
# 2010 플러그
# import sys
# a = int(sys.stdin.readline())
# result = 0
# for i in range(a):
#     b = int(sys.stdin.readline())
#     result +=b
# print(result - (a-1))

# 9295 주사위
# a = int(input())
# for i in range(a):
#     a1,a2 = map(int, input().split())
#     print("Case %d: %d" %(i+1, a1+a2))

# 10991 별 찍기 - 16
# a = int(input())
# for i in range(a):
#     print(" "*(a-(i+1))+ "* "*(i+1))

# 2921 도미노
# a = int(input())
# sum = 0
# for i in range(a+1):
#     for j in range(i, a+1):
#         sum += (i+j)
# print(sum)

# 1978 소수 찾기
# a = int(input())
# tempList = list(map(int, input().split()))
# count = 0
# for num in tempList:
#     error = 0
#     if num > 1:
#         for i in range(2, num+1):
#             if num % i == 0:
#                 error += 1
#         if error == 1:
#             count+=1
#     else:
#         continue
# print(count)   
       
# 2581 소수
# a = int(input())
# b = int(input())
# tempList = list()
# for num in range(a, b+1):
#     error = 0
#     if num>1:
#         for i in range(2,num):
#             if num % i == 0:
#                 error += 1
#                 break
#         if error == 0:
#             tempList.append(num)
# if len(tempList)>0:
#     print(sum(tempList))
#     print(tempList[0])
# else:
#     print(-1)

# 2747번 피보나치 수
# num = int(input())
# a, b = 0, 1
# for i in range(num):
#     a, b = b, a+b
# print(a)

# 2501번 약수 구하기
# n, k = map(int, input().split())
# arr = []
# for i in range(1, n+1):
#     if n % i == 0:
#         arr.append(i)

# if k>len(arr):
#     print(0)
# else:
#     print(arr[k-1])

# 2576번 홀수
# arr = []
# for i in range(7):
#     a = int(input())
#     if a%2 != 0: arr.append(a)
# if arr:
#     print(sum(arr))
#     print(min(arr))
# else:
#     print(-1)

# 2490번 윷놀이
# for i in range(3):
#     arr = list(map(int, input().split()))
#     if arr.count(0) == 1:
#         print("A")
#     elif arr.count(0) == 2:
#         print("B")
#     elif arr.count(0) == 3:
#         print("C")
#     elif arr.count(0) == 4:
#         print("D")
#     else:
#         print("E")
        
# 10797번 10부제
# a = int(input())
# arr = list(map(int, input().split()))
# print(arr.count(a))

# 2506번 점수계산
# n = int(input())
# arr = list(map(int, input().split()))
# sum =0
# result = 0
# for i in range(n):
#     if arr[i] == 1:
#         sum += 1
#         result += sum
#     else:
#         sum = 0
        
# print(result)

# 2455번 지능형 기차
# arr = list()
# people = 0
# for _ in range(4):
#     a, b = map(int, input().split())
#     people += b
#     people -= a
#     arr.append(people)
    
# print(max(arr))
    
