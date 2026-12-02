import sys

input = [int(x) for x in sys.stdin.readlines()]
freq = {}
for x in input:
    if not x in freq:
        freq[x] = 0
    freq[x] += 1

l = [(f, x) for x,f in freq.items()]
l.sort()
print(l[-1][1]*l[-2][1]*l[-3][1])
print(l[0][1]*l[1][1]*l[2][1])
