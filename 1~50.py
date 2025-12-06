# 2557 Hello World
# print('Hello World!')

# 1000 A+B
# a, b = map(int,input().split())
# print(a+b)

# 1008 A/B 문제
# a,b = map(int, input().split())
# print(a/b)

# 2558 A+B 2줄로 입력 받기
# a = int(input())
# b = int(input())
# print(a+b)

# 2588 곱셈 (세자리 수 * 세자리 수)
# 곱셈 연산 과정을 넷째 줄까지 차례대로 출력
# a = int(input())
# b = input()
# print(a*int(b[2]))
# print(a*int(b[1]))
# print(a*int(b[0]))
# print(a*int(b))

# 3046 R2 구하기 (R1 과 S를 입력)
# R1,S = map(int, input().split())
# R2 = S*2 - R1
# print(R2)

# 2163 초콜릿 자르기
#가로 M, 세로 N (N행 M열)
# N, M = map(int, input().split())
# res = (N-1)+(N)*(M-1)
# print(res)

# 10699 서울의 오늘 날짜 출력 프로그램
# from datetime import datetime
# print(str(datetime.now())[:10])

# 2525 오븐 시계 끝나는 시간을 분 단위로 자동 계산
# H, M = map(int, input().split())
# m = int(input())

# H += m //60
# M += m % 60
# if M >= 60:
#     H+=1
#     M-=60
# if H>=24:
#     H-=24

# print(H,M)

# 2530 인공지능 시계
# H, M, S = map(int, input().split())
# s = int(input())

# S += s % 60
# s //= 60
# if S >=60:
#     S-= 60
#     M+=1

# M += s % 60
# s //= 60
# if M >= 60:
#     M-= 60
#     H+= 1
# H += s 
# while H >= 24:
#     H -= 24 
# print(H,M,S)

# 11653 소인수분해
# a = int(input())
# i =2
# while a !=1:
#     if a%i == 0:
#         a /= i
#         print(i)
#     else: i += 1

# 1789 수들의 합
# a = int(input())
# n = 1
# while n*(n+1)/2 <=a:
#     n+=1
# print(n-1)

# 10039 평균 점수
# / 연산자를 사용하면 나누어 떨어져도 10.0 같이 실수형
# total = 0
# for _ in range(5):
#     a = int(input())
#     if a<40:
#         a = 40
#     total += a
# print(total // 5)

# 1934 최소공배수
# 알고리즘: 최대 공약수를 구하고 각 수 곱해서 최대공약수로 나누기

# def gcd(x, y): # 최대공약수 구하기
#     if y ==0:
#         return x
#     else:
#         return gcd(y, x%y)
    
# def lcm(x, y): # 최소 공배수 구하기
#     a = (x*y)//gcd(x,y)
#     return a

# case = int(input())
# for _ in range(case):
#     a,b = map(int, input().split())
#     print(lcm(a,b))
    
# 2480 주사위 세개
# a,b,c = map(int, input().split())
# if a==b==c:
#     print(10000+a*1000)
# elif a==b:
#     print(1000+a*100)
# elif a==c:
#     print(1000+a*100)
# elif c==b:
#     print(1000+b*100)
# else:
#     print(100* max(a,b,c))
   
# 4101 크냐?
# while True:
#     a, b = map(int, input().split())
#     if a==0 and b== 0:
#         break
#     if a>b:
#         print('Yes')
#     else:
#         print('No')
    
# 10156 과자
# a,b,c = map(int, input().split())
# res = a*b-c
# if res>=0:
#     print(res)
# else: print(0)

# 3009 네 번째 점
# x_coord = []
# y_coord = []
# for _ in range(3):
#     a, b = map(int, input().split())
#     x_coord.append(a)
#     y_coord.append(b)

# for i in range(3):
#     if x_coord.count(x_coord[i]) ==1:
#         x = x_coord[i]
#     if y_coord.count(y_coord[i]) ==1:
#         y = y_coord[i]

# print(x, y)

# 2476 주사위 게임
# case = int(input())
# answer = 0
# for _ in range(case):
#     a,b,c = map(int, input().split())
#     if a==b==c:
#         answer = max(answer, 10000+a*1000)
#     elif a==b:
#         answer = max(answer,1000+a*100)
#     elif a==c:
#         answer = max(answer, 1000+a*100)
#     elif c==b:
#         answer = max(answer, 1000+b*100)
#     else:
#         answer = max(answer, 100* max(a,b,c))

# print(answer)
   
# 2754 학점계산
# Dictionary를 사용하여 키, 값으로 2개의 요소를 하나로 묶어 표현하는 자료형 사용
# dic = {'A+':'4.3', 'A0':'4.0', 'A-':'3.7',
#        'B+':'3.3', 'B0':'3.0', 'B-':'2.7',
#        'C+':'2.3', 'C0':'2.0', 'C-':'1.7',
#        'D+':'1.3', 'D0':'1.0', 'D-':'0.7', "F":"0.0" }
# alp = input()
# print(dic[alp])

# 7567 그릇
# disk = list(str(input()))
# answer = 0
# for i in range(len(disk)):
#     if i==0:
#         answer+=10
#     elif disk[i]!=disk[i-1]:
#         answer+=10
#     else:
#         answer +=5
# print(answer)

# 5063 TGN
# case = int(input())
# for _ in range(case):
#     a,b,c = map(int, input().split())
#     if b-a >c:
#         print("advertise")
#     elif b-a == c:
#         print("does not matter")
#     else:
#         print("do not advertise")

# 10102 개표
# case = int(input())
# inputStr = str(input())
# result = 0
# for i in range(case):
#     if inputStr[i] == "A":
#         result+=1
#     else:
#         result -=1
# if result > 0:
#     print("A")
# elif result == 0:
#     print("Tie")
# else:
#     print("B")
        
# 10886 0 = not cute/ 1 = cute
# case = int(input())
# vote = 0
# for _ in range(case):
#     a = int(input())
#     if a==1:
#         vote+=1
#     else: vote -=1

# if vote>0:
#     print("Junhee is cute!")
# else:
#     print("Junhee is not cute!")

# 10988 팰린드롬인지 확인하기
# inputStr = str(input())
# if inputStr == inputStr[::-1]:
#     print(1)
# else:
#     print(0)

# 5086 배수와 약수
# while True:
#     a,b = map(int, input().split())
#     if a==b==0:
#         break
#     elif b%a ==0:
#         print("factor")
#     elif a%b == 0:
#         print("multiple")
#     else:
#         print("neither")

# 5717 상근이의 친구들
# while True:
#     a,b = map(int, input().split())
#     if a==b==0:
#         break
#     else:
#         print(a+b)

# 9610 사분면
# case = int(input())
# q1 =0; q2=0; q3=0; q4=0; axis=0
# for _ in range(case):
#     a,b = map(int, input().split())
#     if a==0 or b==0:
#         axis +=1
#     if a>0 and b>0:
#         q1+=1
#     if a<0 and b>0:
#         q2+=1
#     if a<0 and b<0:
#         q3+=1
#     if a>0 and b<0:
#         q4+=1
# print("Q1: %d\nQ2: %d\nQ3: %d\nQ4: %d\nAXIS: %d" %(q1, q2, q3, q4, axis))

# 9506 약수들의 합
# while True:
#     num = int(input())
#     if num == -1:
#         break
#     arr=[]
#     for i in range(1, num):
#         if num%i==0:
#             arr.append(i)
#     if sum(arr)== num:
#         print(num, " = ", " + ".join(str(i) for i in arr), sep="")
#     else:
#         print(num, "is NOT perfect.")
        
# 10162 전자레인지
# 연산자 ‘/’와 ‘//’의 차이
# /는 나눗셈을 의미하며 결과가 float로 나타납니다.
# //는 나눗셈을 의미하며 결과가 int로 나타납니다.
# num = int(input())
# a=0;b=0;c=0
# if num//300>0:
#     a= num//300
#     num = num -a*300
# if num//60>0:
#     b = num//60
#     num = num - b*60
# if num//10>0:
#     c = num // 10
#     num = num -c*10
# if num>0:
#     print(-1)
# else:
#     print(a,b,c)
    
# 10103 주사위 게임
# case = int(input())
# x = y = 100
# for _ in range(case):
#     a, b = map(int, input().split())
#     if a > b:
#         y -= a
#     elif a < b:
#         x -= b
        
# print(x, y, sep = "\n")

# 10214 Baseball
# case = int(input())
# x = y =0
# for _ in range(case):
#     for i in range(9):
#         a,b = map(int, input().split())
#         x+=a
#         y+=b
#     if x>y:
#         print("Yonsei")
#     elif x<y:
#         print("Korea")
#     else:
#         print("Draw")
        
# 11557 Yangjojang of The Year
# case = int(input())
# for _ in range(case):
#     n = int(input())
#     alcohol = {}
#     temp = 0
#     for _ in range(n):
#         school, spend = map(str, input().split())
#         alcohol[int(spend)]= school
#     for i in alcohol.keys():
#         if temp<i:
#             temp = i
#     print(alcohol[temp])
    
# 10757 큰 수 A+B
# a,b = map(int, input().split())
# print(a+b)

# 2914 저작권
# a,b = map(int, input().split())
# print(a*(b-1)+1)

# 5355 화성 수학
# case = int(input())
# for _ in range(case):
#     expr = list(map(str, input().split()))
#     answer = 0
#     for i in range(len(expr)):
#         if i==0:
#             answer += float(expr[i])
#         elif expr[i] == '@':
#             answer *= 3
#         elif expr[i] == '%':
#             answer += 5
#         elif expr[i] == '#':
#             answer -= 7
#     print("%0.2f" % (answer))    
        
# 2935 소음
# a = int(input())
# op = str(input())
# b = int(input())

# if op == '+':
#     print(a+b)
# else:
#     print(a*b)

        
    

