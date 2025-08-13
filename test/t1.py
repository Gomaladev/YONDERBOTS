from itertools import combinations
arr = list(map(int,input().split()))
s = int(input())
c = 0
for i in range(1,len(arr)+1):
    for j in combinations(arr,i):
        if sum(j)==s:
            c=1
            break
if c==1:        
    print("True")
else:
    print('False')           