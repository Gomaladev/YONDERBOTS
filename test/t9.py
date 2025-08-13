m = list(map(int,input().split()))
s = list(set(m))
s.sort()
print(s[-2])