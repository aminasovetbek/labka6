n = int(input())
num = list(map(int, input().split()))
result = all(map(lambda x : x >= 0, num))
if result:
    print("Yes")
else:
    print("No")