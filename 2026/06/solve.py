import sys

conn = [x.rstrip().split("-") for x in sys.stdin.readlines()]
G = {}
d = {}
for u, ll in conn:
    G[u] = []
    d[u] = 0
    for x in ll.split(","):
        G[x] = []
        d[x] = 0
for u, l in conn:
    for v in l.split(","):
        G[u].append(v)
        d[u] += 1
        G[v].append(u)
        d[v] += 1

M = {}
U = set()

for u, deg in d.items():
    if deg == 2:
        M[(0, 0)] = u
        U.add(u)
        break

j0 = 1
while True:
    u = M[(0, j0 - 1)]
    ll = G[u]
    end = False
    for x in ll:
        if len(G[x]) == 3 and x not in U:
            M[(0, j0)] = x
            U.add(x)
            break

    for x in ll:
        if len(G[x]) == 2 and x not in U:
            M[(0, j0)] = x
            U.add(x)
            end = True
            break

    if end:
        break
    j0 += 1

i0 = 1
while True:
    u = M[(i0 - 1, 0)]
    ll = G[u]
    end = False
    for x in ll:
        if len(G[x]) == 3 and x not in U:
            M[(i0, 0)] = x
            U.add(x)
            break
    for x in ll:
        if len(G[x]) == 2 and x not in U:
            M[(i0, 0)] = x
            U.add(x)
            end = True
            break
    if end:
        break

    i0 += 1

for i in range(1, i0 + 1):
    for j in range(1, j0 + 1):
        v1 = M[(i - 1, j)]
        v2 = M[(i, j - 1)]
        for x in G[v1]:
            if x in G[v2] and x not in U:
                M[(i, j)] = x
                U.add(x)

print(M[(i0 / 2, j0 / 2)])


c1 = (0, 0)
c2 = (0, 0)
c3 = (0, 0)
c2026 = (0, 0)
for c, x in M.items():
    if x == "1":
        c1 = c
    elif x == "2":
        c2 = c
    elif x == "3":
        c3 = c
    elif x == "2026":
        c2026 = c


def rot(c):
    return (c[1], i0 - c[0])


for _ in range(4):
    if c1[0] - c2[0] != 47 - 29 or c1[1] - c2[1] != 30 - 59:
        c1 = rot(c1)
        c2 = rot(c2)
        c3 = rot(c3)
        c2026 = rot(c2026)
    else:
        break

print(c1, c2, c3, c2026)
c2026 = (c2026[0] - c1[0] + 47, c2026[1] - c1[1] + 30)
print(c2026)
