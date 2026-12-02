import sys

program = sys.stdin.readlines()[0].rstrip()

# part 2
if True:
    freq = {}
    for x in "rvbgyo":
        freq[x] = 0
    for op in program:
        freq[op] += 1
    program = 'r' * freq['r'] + 'v' * freq['v'] + 'b' * freq['b'] + 'g' * freq['g'] + 'y' * freq['y'] + 'o' * freq['o']

pos = 0
colors = "roygbv"
for op in program:
    pos += 1
    while colors[pos % len(colors)] != op:
        pos += 1

print(pos)

