from collections import Counter
lst = list(map(int,input().split()))
c = Counter(lst)
if lst:
    print(c.most_common(1)[0][0])
    print("List is empty")