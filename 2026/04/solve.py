import sys

def insmin(x):
    for l in range(1, len(x)+1):
        equiv = list(' ' * l)
        valid = True
        for i, c in enumerate(x):
            if c == '?':
                continue
            if equiv[i % l] != ' ':
                if equiv[i % l] != c:
                    valid = False
                    break
            else:
                equiv[i % l] = c
        if valid:
            return l


codes = [x.rstrip() for x in sys.stdin.readlines()]
code = "".join(codes)

print(sum(insmin(x) for x in codes))
print(insmin(code))
