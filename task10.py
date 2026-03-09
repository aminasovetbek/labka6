n = int(input())
nums = list(map(int, input().split()))
result = map(bool, nums)
print(sum(result))