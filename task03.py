n = int(input())
words = input().split()
result = map(lambda x: f"{x[0]}:{x[1]}", enumerate(words))
print(*result)