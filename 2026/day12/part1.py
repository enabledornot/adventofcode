# class Position:
#     def __init__(self, i, j, board):
#         self.i = i
#         self.j = j
#         self.board = board
#     def __add__(self, other):
#         return Position(self.i + other.i, self.j + other.j, self.board)
#     def isValid(self):
#         return self.i >= 0 and self.i < len(self.board) and self.j >= 0 and self.j < len(self.board[0])
#     def get(self):
#         if self.isValid():
#             return self.board[self.i][self.j]
#     def __eq__(self, other):
#         return self.i == other.i and self.j == other.j
#     def __hash__(self):
#         return hash((self.i, self.j))
#     def set(self, v):
#         if self.isValid():
#             board[self.i][self.j] = v
#     def __repr__(self):
#         return f"({self.i},{self.j})"

from functools import lru_cache
cache = lru_cache(maxsize=None)
from itertools import count
import heapq
import math
class V:
    def __init__(self, i, j):
        self.i = i
        self.j = j
    def __eq__(self, other):
        return self.i == other.i and self.j == other.j
    def __hash__(self):
        return hash((self.i, self.j))
    def __repr__(self):
        return f"({self.i},{self.j})"
    def __lt__(self, other):
        return (self.i, self.j) < (other.i, other.j)
    def __add__(self, other):
        return V(self.i + other.i, self.j + other.j)
    def __sub__(self, other):
        return V(self.i - other.i, self.j - other.j)
    def __neg__(self):
        return V(-self.i, -self.j)
    def __int__(self):
        return abs(self.i) + abs(self.j)
    def __floordiv__(self, other):
        return V(self.i // other,self.j // other)
    def __mod__(self, other):
        return V(self.i % other,self.j % other)
class PV:
    def __init__(self, v, p):
        self.v = v
        self.p = p
    def __eq__(self, other):
        return self.v == other.v and self.p == other.p
    def __hash__(self):
        return hash((self.v, self.p))
    def __repr__(self):
        return f"({self.v},{self.p})"
    # def __add__(self, other):
    #     return V(self.i + other.i, self.j + other.j)
    # def __sub__(self, other):
    #     return V(self.i - other.i, self.j - other.j)
    # def __neg__(self):
    #     return V(-self.i, -self.j)
    # def __int__(self):
    #     return abs(self.i) + abs(self.j

class Board(list):
    def __init__(self, rows):
        super().__init__(rows)
    def __getitem__(self, x):
        if isinstance(x, V):
            if x.i >= 0 and x.i < len(self) and x.j >= 0 and x.j < len(self[0]):
                return super().__getitem__(x.i)[x.j]
        else:
            return super().__getitem__(x)
    def __setitem__(self, x, v):
        if isinstance(x, tuple):
            i, j = x
            super().__getitem__(i)[j] = v
            return
        elif isinstance(x, V):
            super().__getitem__(x.i)[x.j] = v
    def new(self):
        newList = []
        for _ in range(len(self)):
            newList.append([None]*len(self[0]))
        return Board(newList)
    def __repr__(self):
        return "\n".join(self)
    
class Board3(list):
    def __init__(self, rows):
        super().__init__(rows)
    def __getitem__(self, x):
        if isinstance(x, PV):
            if x.v.i >= 0 and x.v.i < len(self) and x.v.j >= 0 and x.v.j < len(self[0]) and x.p >= 0 and x.p < len(self[0][0]):
                return super().__getitem__(x.i)[x.j][x.p]
        else:
            return super().__getitem__(x)
    def __setitem__(self, x, v):
        if isinstance(x, PV):
            if x.v.i >= 0 and x.v.i < len(self) and x.v.j >= 0 and x.v.j < len(self[0]) and x.p >= 0 and x.p < len(self[0][0]):
                super().__getitem__(x.i)[x.j][x.p] = v
    def new(self):
        newList = []
        for _ in range(len(self)):
            newList.append([None]*len(self[0]))
        return Board(newList)
    def __repr__(self):
        return "\n".join(self)

def parse():
    recursives = {}
    mundanes = {}
    with open('input.txt','r') as f:
        room_split = f.read().split("Room ")[1:]
    for room in room_split:
        s = room.split('\n\n')
        label = s[0][1]
        recursive = s[1].split('\n')
        mundane = s[2].split('\n')
        recursives[label] = Board(recursive)
        mundanes[label] = Board(mundane)
    return recursives, mundanes

# def astar(start, is_goal, neighbors, heuristic):
#     tie = count()
#     open_heap = [(heuristic(start), next(tie), 0, start)]
#     best_g = {start: 0}

#     while open_heap:
#         _, _, g, node = heapq.heappop(open_heap)
#         if g > best_g[node]:
#             continue
#         if is_goal(node):
#             return g
#         for nxt, cost in neighbors(node):
#             new_g = g + cost
#             if new_g < best_g.get(nxt, float("inf")):
#                 best_g[nxt] = new_g
#                 heapq.heappush(open_heap, (new_g + heuristic(nxt), next(tie), new_g, nxt))
#     return None
def build_dist_default():
    difal = []
    for i in range(dim):
        difal.append([])
        for j in range(dim):
            difal[-1].append([math.inf]*dim)
    return Board3(difal)
def build_2d_dist():
    difal = []
    for i in range(dim):
        difal.append([math.inf]*dim)
    return Board(difal)
def dijkstra(starts, targets, neighbors):
    dist = {}
    pq = []
    settled = set()
    targets = set(targets)
    for s in starts:
        dist[s] = 0
        heapq.heappush(pq, (0, s))
    while pq and targets:
        d, u = heapq.heappop(pq)
        if u in settled:
            continue
        settled.add(u)
        targets.discard(u)
        for v, w in neighbors(u):
            nd = d + w
            if nd < dist.get(v, math.inf):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
def get_default():
    results = []
    for m in mundanes:
        
        r = [-1,-1,-1,-1]
        mundane = mundanes[m]
        dim = len(mundane)
        for (i, row) in enumerate(mundane):
            for (j, c) in enumerate(row):
                if i == 0 and c == '.':
                    r[0] = j
                    results.append(V(i,j))
                elif i == dim-1 and c == '.':
                    r[1] = j
                    results.append(V(i,j))
                elif j == 0 and c == '.':
                    r[2] = i
                    results.append(V(i,j))
                elif j == dim-1 and c=='.':
                    r[3] = i
                    results.append(V(i,j))
        # print(m,r)
    return results       

all_directions = [
    V(0,1),
    V(0,-1),
    V(1,0),
    V(-1,0)
]

@cache
def min_dist_rec(side, board, depth=8):
        sides = [
            V(0,dim // 2),
            V(dim // 2, dim - 1),
            V(dim - 1, dim // 2),
            V(dim // 2, 0),
            
        ]
        starts = set([side])
        targets = set(sides) - starts
        def neighbors(node):
            if depth == 0:
                b = mundanes[board]
                for d in all_directions:
                    r = b[node.v + d]
                    if r != None:
                        yield (r, 1)
            else:
                b = recursives[board]
                for d in all_directions:
                    r = b[node.v + d]
                    d = min_dist_rec(sides[(side + 2) % 4], b, depth=depth-1)
                    if r != None:
                        yield (r, d)
        result = []
        dijk = dijkstra(starts, targets, neighbors)
        for tar in targets:
            result.append((tar, dijk[tar]))
        return tuple(result)

STEP = [V(-1, 0), V(0, 1), V(1, 0), V(0, -1)] 

def opposite(s):
    return (s + 2) % 4

def mid_cell(s):                                  # edge-centre cell/child for side s
    m = dim // 2
    return [V(0, m), V(m, dim - 1), V(dim - 1, m), V(m, 0)][s]

@cache
def table(letter, depth):
    rows = []
    for s in range(4):
        if depth == 0:
            b = mundanes[letter]
            def neighbors(c):
                for st in STEP:
                    n = c + st
                    if b[n] == '.':
                        yield n, 1
            targets = [mid_cell(t) for t in range(4)]
            dist = dijkstra([mid_cell(s)], targets, neighbors)
        else:
            g = recursives[letter]
            def neighbors(node):
                c, cs = node
                sub = table(g[c], depth-1)
                for t in range(4):
                    if t != cs and sub[cs][t] != math.inf:
                        yield (c,t), sub[cs][t]
                n = c + STEP[cs]
                if g[n] != None:
                    yield (n, opposite(cs)), 1
                    
            targets = [(mid_cell(t), t) for t in range(4)]
            dist = dijkstra([(mid_cell(s), s)], targets, neighbors)
        rows.append(tuple(dist.get(tg, math.inf) for tg in targets))
    return tuple(rows)
#     # recursives[]
#     starts = set([])
#     for goal in DEFAULT_GOALS:
#         def is_goal(node):
#             return node.v == goal.v
#         def neighbours(node):
#             return min_dist_rec(node, depth=depth-1)
#         def heuristic(node):
#             return int(node - goal)
#         yield goal, astar(start, is_goal, neighbours, heuristic)
    
def find_min_dist():
    start = None
    default_start = [(PV(V(i, 0),p),0) for i in range(dim) for p in range(dim)]
    print(default_start)
    def is_goal(node):
        if node == None:
            return False
        return node.j == dim - 1
    def neighbours(node):
        if node == None:
            return default_start
        return min_dist_rec(node)
    return astar(start, is_goal, neighbours, heuristic)
@cache
def get_val(v, l='T', depth=2):
    if depth == 0:
        return mundanes[l][v]
    scale = dim**depth
    board_letter = recursives[l][v // scale]
    return get_val(v % scale, board_letter, depth=depth-1)
def find_min_dist_extreme(depth=2):
    side = dim ** (depth + 1)
    def open_cell(v):
        return 0 <= v.i < side and 0 <= v.j < side and get_val_fast(v, depth=depth) == '.'
    def neighbors(node):
        for d in all_directions:
            np = node + d
            if open_cell(np):
                yield (np, 1)
    starts  = [V(i, 0)        for i in range(side) if open_cell(V(i, 0))]
    targets = [V(i, side - 1) for i in range(side) if open_cell(V(i, side - 1))]
    return dijkstra(starts, targets, neighbors)
    
def summarize(path, depth):
    side = dim ** (depth + 1)
    steps = len(path) - 1
    horiz = sum(1 for a, b in zip(path, path[1:]) if a.i == b.i)
    vert = steps - horiz
    print(f"depth={depth} steps={steps} horiz={horiz} vert={vert} "
          f"extra_horiz={horiz - (side - 1)} start_row={path[0].i} end_row={path[-1].i}")
    for L in range(depth + 1):                 # L=0: T's grid, L=depth: mundane rooms
        blocks = [v // dim**(depth - L) for v in path]
        seq = [blocks[0]] + [b for a, b in zip(blocks, blocks[1:]) if b != a]
        print(f"  level {L}: {len(seq)} blocks", seq if len(seq) <= 25 else "")

def vertical_by_level(path, depth):
    counts = [0] * (depth + 2)
    for a, b in zip(path, path[1:]):
        if a.i == b.i:
            continue
        for L in range(depth + 1):            # L=0 coarsest
            s = dim ** (depth - L)
            if a.i // s != b.i // s:
                counts[L] += 1
                break
        else:
            counts[depth + 1] += 1             # step stays inside one mundane room
    return counts
@cache
def room_letter(room, depth):
    # room = which mundane room, in room units: v // dim
    l, r = 'T', room
    for k in range(depth, 0, -1):
        s = dim ** (k - 1)
        l = recursives[l][r // s]   # top digit picks the next grid entry
        r = r % s                   # pass the rest down
    return l

def get_val_fast(v, depth):
    return mundanes[room_letter(v // dim, depth)][v % dim]

def crossing_positions(path, depth, L):
    s = dim ** (depth - L)            # block size at level L
    pos = []
    for a, b in zip(path, path[1:]):
        if a.i // s != b.i // s:      # vertical step across a level-L boundary
            pos.append(a.j % s)       # where along that boundary
        elif a.j // s != b.j // s:    # horizontal step across a level-L boundary
            pos.append(a.i % s)
    return pos

# p = crossing_positions(path, 2, 0)   # boundaries between 361×361 blocks
# print(len(p), sorted(set(p)), "middle =", dim**2 // 2)

global recursives, mundanes, dim, DEFAULT_GOALS
recursives, mundanes = parse()
dim = len(recursives['T'])
# DEFAULT_GOALS = frozenset(get_default()) 
# for i in range(9):
#     d, path = find_min_dist_extreme(depth=i)
#     summarize(path, i)
#     print(vertical_by_level(path, i))
#     p = crossing_positions(path, 2, 0)
#     print(len(p), sorted(set(p)), "middle =", dim**2 // 2)

# # stats(mundanes)
# r = find_min_dist()
# print(r)

r = table('T', 9)[3][1]
print(r)