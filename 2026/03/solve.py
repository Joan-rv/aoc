import sys

data = [l.rstrip() for l in sys.stdin.readlines()]

n = len(data)
m = len(data[0])

res = 0
for k in range(1, min(n, m)):
    for i in range(n - k):
        for j in range(m - k):
            if data[i][j] == '#' and data[i][j+k] == '#' and data[i+k][j] == '#' and data[i+k][j+k] == '#':
                res += 1

print(res)

# part 2

res = 0
for k in range(1, min(n, m)):
    for i in range(n - k):
        for j in range(m - k):
            for rot in range(k):
                if data[i][j+rot] == '#' and data[i+rot][j+k] == '#' and data[i+k-rot][j] == '#' and data[i+k][j+k-rot] == '#':
                    res += 1

print(res)
