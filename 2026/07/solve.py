import sys
import heapq
from z3 import *

inp = [x.rstrip().split(" ") for x in sys.stdin.readlines()]

I = {}
R = {}
B = {}
for ll in inp:
    I[ll[0]] = list()
    B[ll[0]] = list()
    R[ll[0]] = list()
for ll in inp:
    I[ll[0]].append(ll)
    if ll[2] == "at":
        pass
    elif ll[2] == "between":
        w = ll[0]
        u = ll[3]
        v = ll[5]
        B[w].append(u)
        B[w].append(v)
        if v not in R:
            R[v] = list()
        if u not in R:
            R[u] = list()
        R[v].append(ll)
        R[u].append(ll)
    else:
        u = ll[0]
        v = ll[4]
        if v not in R:
            R[v] = list()
        R[v].append(ll)
        B[u].append(v)


pos = {}
vis = set()

def calc(u):
    if u in pos:
        return
    if u in vis:
        return

    vis.add(u)

    for r in R[u]:
        if r[2] == "between":
            v = r[0]
            if r[3] == u:
                w = r[5]
            else:
                w = r[3]
            if v in vis or w in vis:
                continue
            calc(v)
            calc(w)
            if v in pos and w in pos:
                pos[u] = (2*pos[v][0] - pos[w][0], 2*pos[v][1] - pos[w][1])
        else:
            v = r[0]
            if v in vis:
                continue
            calc(v)
            if v in pos:
                d = [int(x) for x in r[2].split(",")]
                d = (d[0], d[1])
                pos[u] = (pos[v][0] - d[0], pos[v][1] - d[1])


    if u not in I:
        return
    for i in I[u]:
        if i[2] == "at":
            coord = [int(x) for x in i[3].split(",")]
            pos[u] = (coord[0], coord[1])
        elif i[2] == "between":
            v = i[3]
            w = i[5]
            calc(v)
            calc(w)
            if v not in pos or w not in pos:
                continue
            pos[u] = ((pos[v][0] + pos[w][0]) // 2, (pos[v][1] + pos[w][1]) // 2)
        else:
            v = i[4]
            if v not in pos:
                calc(v)
            if v not in pos:
                continue
            d = [int(x) for x in i[2].split(",")]
            d = (d[0], d[1])
            pos[u] = (pos[v][0] + d[0], pos[v][1] + d[1])

s = Solver()
s.set(unsat_core=True)
def calc2(u):
    """
    if u in vis:
        return
    vis.add(u)

    for r in R[u]:
        if r[2] == "between":
            v = r[0]
            if r[3] == u:
                w = r[5]
            else:
                w = r[3]
            calc2(v)
            calc2(w)
            #pos[u] = (2*pos[v][0] - pos[w][0], 2*pos[v][1] - pos[w][1])
            ux = Int(u + 'x')
            uy = Int(u + 'y')
            vx = Int(v + 'x')
            vy = Int(v + 'y')
            wx = Int(w + 'x')
            wy = Int(w + 'y')
            s.add(ux == 2*vx - wx, uy == 2*vy - wy)
        elif r[2] == "at":
            return 1/0
        else:
            v = r[0]
            calc2(v)
            d = [int(x) for x in r[2].split(",")]
            d = (d[0], d[1])
            # pos[u] = (pos[v][0] - d[0], pos[v][1] - d[1])
            ux = Int(u + 'x')
            uy = Int(u + 'y')
            vx = Int(v + 'x')
            vy = Int(v + 'y')
            s.add(ux == vx - d[0], uy == vy - d[1])


    if u not in I:
        return
    """
    for idx, i in enumerate(inp):
        u = i[0]
        if i[2] == "at":
            coord = [int(x) for x in i[3].split(",")]
            pos[u] = (coord[0], coord[1])
            ux = Real(u + 'x')
            uy = Real(u + 'y')
            s.assert_and_track(And(ux == coord[0], uy == coord[1]), f"line{idx}")
        elif i[2] == "between":
            v = i[3]
            w = i[5]
            #calc2(v)
            #calc2(w)
            # pos[u] = ((pos[v][0] + pos[w][0]) // 2, (pos[v][1] + pos[w][1]) // 2)
            ux = Real(u + 'x')
            uy = Real(u + 'y')
            vx = Real(v + 'x')
            vy = Real(v + 'y')
            wx = Real(w + 'x')
            wy = Real(w + 'y')
            s.assert_and_track(And(2*ux == (vx + wx) , 2*uy == (vy + wy)), f"line{idx}")

        else:
            v = i[4]
            #calc2(v)
            d = [int(x) for x in i[2].split(",")]
            d = (d[0], d[1])
            ux = Real(u + 'x')
            uy = Real(u + 'y')
            vx = Real(v + 'x')
            vy = Real(v + 'y')
            s.assert_and_track(And(ux == vx + d[0], uy == vy + d[1]), f"line{idx}")
            # pos[u] = (pos[v][0] + d[0], pos[v][1] + d[1])

calc("SHOVEL")
print(pos["SHOVEL"])
#calc("X")
#print(pos["X"])
vis.clear()
calc2("X")
print(s.check())
if s.check() == sat:
    m = s.model()
    print(m[Real("SHOVELx")])
    print(m[Real("SHOVELy")])
    print(m[Real("Xx")])
    print(m[Real("Xy")])
else:
    for c in s.unsat_core():
        print(c, inp[int(str(c)[4:])])
