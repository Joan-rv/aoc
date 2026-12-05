import sys

buttons = [b.rstrip()[1:-1] for b in sys.stdin.readlines()[0].split(" ")]
print(buttons)


def sim(n, b):
    if b == "oct":
        return int(oct(n)[2:])
    elif b == "bksp":
        s = str(n)
        if len(s) == 1:
            return 0
        else:
            return int(s[:-1])
    elif len(b) == 1:
        return int(str(n) + b)
    elif b[0] == "*":
        m = int(b[1])
        return n * m
    elif b[0] == "/":
        m = int(b[1])
        return n // m
    elif b[2] == ">":
        s = str(n)
        s = s.replace(b[0], b[3])
        return int(s)


reach = set()
newreach = {0}
prevlen = -1
while len(reach) != prevlen:
    prevlen = len(reach)
    reach.update(newreach)
    print(len(reach))
    newreach.clear()
    for x in reach:
        for b in buttons:
            n = sim(x, b)
            if len(str(n)) <= 4:
                newreach.add(n)
print(sum(reach))
