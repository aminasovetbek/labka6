n = int(input())
numbers = list(map(int, input().split()))
result = len(list(filter(lambda x: x % 2 == 0, numbers)))
print(result)