arr = list(map(int,input().split()))
K = int(input())
n = len(arr)
max_len = 0
left = 0
curr_sum = 0
for right in range(n):
    curr_sum += arr[right]
    while curr_sum > K and left <= right:
        curr_sum -= arr[left]
        left += 1
    max_len = max(max_len, right - left + 1)
print(max_len)