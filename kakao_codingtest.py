# 2번 시간초과 답안

# def solution(s):
#     # Write your code here
#     s = list(s)
#     s.sort(reverse = True)
#     answer = ""
#     length = len(s)
    
#     if len(set(s)) == 1:
#         return ''.join(s)
#     else:
#         for i in range(length):
#             answer += s[0]
#             del s[0]
#             s.reverse()
            
#         answer = answer[::-1]
#         return answer
    
# 2번 FIFO 큐() 답안

# def solution(s):
#     # Write your code here
#     s = list(s)
#     s.sort(reverse = True)
#     s = deque(s)
    
#     answer = ""
#     length = len(s)
    
#     if len(set(s)) == 1:
#         return ''.join(s)
#     else:
#         temp = int(length / 2) 
#         for i in range(temp):
#             answer += s[0]
#             answer += s[len(s)-1]
#             s.popleft()
#             s.pop()
        
#         if int(length % 2) != 0:
#             answer += s[0]
            
        
#         answer = answer[::-1]
#         return answer
    
# enumerate 사용법

# queryType = ['query1', 'query2', 'query244']        
# for i, query in enumerate(queryType):     
#     print(i,query)
    
    
# print([0]*8)
# print([[0] for _ in range(8)])

# print(len([]))

# result = [3,4,5]
# print('\n'.join(map(str, result)))



# 3번 Friend 관계를 통해서 TOTAL 배열값 반환 문제 dfs 재귀사용

visited = []
count = 0

def solution(n, queryType, students1, students2):
    # Write your code here
    answer = []
    graph = [[] for _ in range(n+1)]
    global visited
    global count

    for i, query in enumerate(queryType):
        if query == "Friend":
            graph[students1[i]].append(students2[i])
            graph[students2[i]].append(students1[i])
            
        else:
            count = 0
            visited = [0]*(n+1)
            visited[students1[i]] = 1
            if len(graph[students1[i]]) == 0:
                count += 1
            else:
                count += 1
                for node in graph[students1[i]]:
                    if visited[node] == 0:
                        visited[node] = 1
                        count += 1
                        dfs(graph, node)
                    
            
            if visited[students2[i]] == 0:
                visited[students2[i]] = 1
                if len(graph[students2[i]]) == 0:
                    count += 1
                else:
                    count += 1
                    for node in graph[students2[i]]:
                        if visited[node] == 0:
                            visited[node] = 1
                            count += 1
                            dfs(graph, node)
            
            answer.append(count)
    
    return answer


def dfs(graph, node):
    global count
    global visited
    for i in graph[node]:
        if visited[i] == 0:
            visited[i] = 1
            count += 1
            dfs(graph, i)
            
            
if __name__ == '__main__':
    # fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    queryType_count = int(input().strip())

    queryType = []

    for _ in range(queryType_count):
        queryType_item = input()
        queryType.append(queryType_item)

    students1_count = int(input().strip())

    students1 = []

    for _ in range(students1_count):
        students1_item = int(input().strip())
        students1.append(students1_item)

    students2_count = int(input().strip())

    students2 = []

    for _ in range(students2_count):
        students2_item = int(input().strip())
        students2.append(students2_item)

    result = solution(n, queryType, students1, students2)

    # fptr.write('\n'.join(map(str, result)))
    # fptr.write('\n')

    # fptr.close()
