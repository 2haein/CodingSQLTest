a,b,v = map(int, input().split( ))
k = 0 # 올라가는데 걸리는 일 수 

k = (v-b)/(a-b)
print(int(k) if k== int(k) else int(k)+1)
