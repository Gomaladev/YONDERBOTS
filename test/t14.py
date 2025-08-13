n = list(map(int,input().split()))
e = []
o = []
for i in n:
    if i % 2 == 0:
        e.append(i)
    else:
        o.append(i)
e = sorted(e, reverse=True) 
o = sorted(o)
a = o + e
print(a)