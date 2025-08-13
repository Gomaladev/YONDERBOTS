from itertools import permutations
n = list(map(int, input().split()))
s = set()
for i in permutations(n):
    s.add(i)
for i in s:
    print(list(i))        