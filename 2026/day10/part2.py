import heapq
from itertools import count
from collections import deque
class Position:
    def __init__(self, i, j, board):
        self.i = i
        self.j = j
        self.board = board
    def __add__(self, other):
        return Position(self.i + other.i, self.j + other.j, self.board)
    def isValid(self):
        return self.i >= 0 and self.i < len(self.board) and self.j >= 0 and self.j < len(self.board[0])
    def get(self):
        if self.isValid():
            return self.board[self.i][self.j]
    def __eq__(self, other):
        return self.i == other.i and self.j == other.j
    def __hash__(self):
        return hash((self.i, self.j))
    def set(self, v):
        if self.isValid():
            board[self.i][self.j] = v
    def __repr__(self):
        return f"({self.i},{self.j})"

    
class Vector:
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

class Board(list):
    def __init__(self, rows):
        super().__init__(rows)
    def __getitem__(self, x):
        if isinstance(x, tuple):
            i, j = x
            return super().__getitem__(i)[j]
        elif isinstance(x, Position):
            return super().__getitem__(x.i)[x.j]
        else:
            return super().__getitem__(x)
    def __setitem__(self, x, v):
        if isinstance(x, tuple):
            i, j = x
            super().__getitem__(i)[j] = v
            return
        elif isinstance(x, Position):
            super().__getitem__(x.i)[x.j] = v
    def new(self):
        newList = []
        for _ in range(len(self)):
            newList.append([None]*len(self[0]))
        return Board(newList)

directions = frozenset([
    Vector(0,1),
    Vector(0,-1),
    Vector(1,0),
    Vector(-1,0)
])


def parse():
    with open('input.txt','r') as f:
        read = f.read().split('\n\n')
    maps = []
    for map in read:
        maps.append(Board(map.split('\n')))
    return maps

class Robot:
    def __init__(self, p, zoneCount):
        self.p = p
        self.mc = [None] * zoneCount
    def __repr__(self):
        return f"R(P={self.p})"

def get_robot_move_count(robot, save_zones, map):
    safe_zone_cost = [None]*len(save_zones)
    worklist = [(robot.p, 0)]
    costs = map.new()
    while len(worklist) != 0:
        # print(worklist)
        p, c = worklist.pop(0)
        costs[p] = c
        if p.get() == 'S':
            sid = save_zones.index(p)
            safe_zone_cost[sid] = c
        for d in directions:
            np = p + d
            if np.get() == None or np.get()=='#':
                continue
            if costs[np]:
                continue
            worklist.append((np, c + 1))
    return safe_zone_cost
def get_robots_move_count(map):
    robots = []
    save_zones = []
    for (i,row) in enumerate(map):
        for (j,c) in enumerate(row):
            if c == '@':
                robots.append(Position(i,j,map))
            elif c == 'S':
                save_zones.append(Position(i,j,map))
    for i in range(len(robots)):
        robots[i] = Robot(robots[i], len(robots))
    # print(robots)
    # print(save_zones)
    robot_options = []
    for robot in robots:
        robot_options.append(get_robot_move_count(robot, save_zones, map))
        # print(robot_options[-1])
        # return
    return robots, save_zones, robot_options

def dijkstraify(grid, safe_zones):
    costs = grid.new()
    worklist = deque()
    for z in safe_zones:
        costs[z] = 0
        worklist.append(z)
    while worklist:
        p = worklist.popleft()
        for d in directions:
            np = p + d
            cell = np.get()
            if cell is None or cell == '#':
                continue
            if costs[np] is not None:
                continue
            costs[np] = costs[p] + 1
            worklist.append(np)
    return costs

class H:
    def __init__(self, map, save_zones):
        self.d = dijkstraify(map, save_zones)
    def lookup(self, state):
        max_dist = 0
        for rp in state:
            if self.d[rp] == None:
                return None
            if self.d[rp] > max_dist:
                max_dist = self.d[rp]
        return max_dist

def find_optimal(robot_options, rid = 0, used_zones=frozenset()):
    if rid == len(robot_options):
        return 0
    robot_option = robot_options[rid]
    min_cost = 99999999999999999999999999999999999999999999999
    for (oid, option) in enumerate(robot_option):
        if option:
            new_zones = set(used_zones)
            new_zones.add(oid)
            cost = find_optimal(robot_options, rid=rid + 1, used_zones=frozenset(new_zones)) + option
            if cost < min_cost:
                min_cost = cost
    return min_cost

class State(frozenset):
    def __add__(self, o):
        if isinstance(o, Vector):
            return State(p + o for p in self)
        return NotImplemented
    def save_add(self, dijk, o):
        new = []
        for p in self:
            neww = p + o
            if dijk[neww] is not None:
                new.append(neww)
            else:
                new.append(p)
        return State(new)
def a_star(robots, save_zones, map):
    open = []
    start = State([robot.p for robot in robots])
    goal = State(save_zones)
    print(start, goal)
    h = H(map, save_zones)
    g = {}
    parent = {}
    tie = count()
    
    g[start] = 0
    heapq.heappush(open, (h.lookup(start), 0, next(tie), start))
    while len(open) != 0:
        _, neg_g, _, state = heapq.heappop(open)
        # print(state)
        e_g = -neg_g
        if e_g > g[state]:
            continue
        # print('heek')
        if state == goal:
            node = state
            c = 0
            while node != start:
                node, d = parent[node]
                c += 1
            return c
        new_g = g[state] + 1
        for d in directions:
            neighbour = state.save_add(h.d, d)
            n_h = h.lookup(neighbour)
            # print(f'r{n_h}')
            if n_h is not None:
                if neighbour not in g or new_g < g[neighbour]:
                    g[neighbour] = new_g
                    parent[neighbour] = (state, d)
                    heapq.heappush(open, (new_g + n_h, -new_g, next(tie), neighbour))
    return -1
maps = parse()
# print(maps)
mult = 1
for map in maps:
    robots, save_zones, robot_options = get_robots_move_count(map)
    optimal = a_star(robots, save_zones, map)
    mult *= optimal
    print(f"optimal {optimal}")
    # asdf
    # print(len(robots))
    # print(len(save_zones))
# print(robot_options)
print(mult)