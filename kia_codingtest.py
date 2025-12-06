# n, b = map(int, input().split())
# num_list = list(map(int, input().split()))
# num_dict= {}

# num_list = sorted(num_list, reverse=True)
# left = num_list[-1]
# right = 2000000000 

# for i in num_list:
#     if(i not in num_dict.keys()):
#         num_dict[i] = 1
#     else:
#         num_dict[i] += 1
        
# while(right - left>1):
#     mid = (right+left)//2
#     cur_cost = 0
#     isLeft = 1
#     for k, v in num_dict.items():
#         if (k<mid):
#             cur_cost += ((mid-k)**2)*v
#             if(cur_cost>b):
#                 right = mid
#                 isLeft = 0
#                 break
#     if isLeft!=0:
#         left = mid

# print(left)


n= int(input())
nums = [0]+list(map(int, input().split()))
arr = [[0 for _ in range(n+1)] for _ in range(n+1)]

for x in range(1, n+1):
    arr[x][n] = 0
    arr[x][n-1] = 1 if nums[n] <x else 0
    for j in range(n-2, 0, -1):
        if(nums[j+1] <x):
            arr[x][j] = arr[x][j+1] +1
        else:
            arr[x][j] = arr[x][j+1]
cnt = 0
for i in range(1, n-1):
    for j in range(i+1, n):
        if(nums[i]<nums[j]):
            cnt += arr[nums[i]][j]
print(cnt)