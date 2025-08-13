n = list(map(int,input().split()))
m = (max(n)*(max(n)+1))//2
print(m - sum(n))