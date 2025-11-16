n, k, m = map(int, input().split())

way1 = (m - k - 1 + n) % n
way2 = (k - m - 1 + n) % n

answer = min(way1, way2)
print(answer)