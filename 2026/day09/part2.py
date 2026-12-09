from copy import deepcopy
# from tqdm import tqdm
import sys

sys.setrecursionlimit(1000000)

def parse():
    with open("input.txt",'r') as f:
        data = f.read().split('\n')[:-1]
    for i in range(len(data)):
        data[i] = list(data[i])
    return data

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
            return board[self.i,self.j]
    def __eq__(self, other):
        return self.i == other.i and self.j == other.j
    def __hash__(self):
        return hash((self.i, self.j))
    def set(self, v):
        if self.isValid():
            board[self.i,self.j] = v
    def __repr__(self):
        return f"({self.i},{self.j})"
    def __lt__(self, other):
        return (self.i, self.j) < (other.i, other.j)
    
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
    def __neg__(self):
        return Vector(-self.i,-self.j)

def copyt(board):
    copied = []
    for line in board:
        copied.append(line.copy())
    return copied

counter = 0

class Board:
    def __init__(self, ary):
        self.ary = ary
        self.saves = []
        self.save_frames = []
        self.counter = 0
    def setup_snake(self, snake):
        self.snake = [snake]
    def __getattr__(self, name):
        return getattr(self.ary, name)
    def __len__(self):
        return len(self.ary)
    def save(self, snake=True):
        # snake=False skips copying the snake, for searches that never touch it
        self.save_frames.append((len(self.saves), snake))
        if snake:
            self.snake.append(self.snake[-1].copy())
    def apply(self, actions):
        for action in actions:
            self.__setitem__((action[0].i,action[0].j),frozenset([action[1]]))
    def unsave(self):
        target, snake = self.save_frames.pop(-1)
        while len(self.saves) > target:
            i, j, old = self.saves.pop(-1)
            self.ary[i][j] = old
        if snake:
            self.snake.pop(-1)
    def get_snake(self):
        return self.snake[-1]
    def set_snake(self, v):
        self.snake[-1] = v
    def __getitem__(self, x):
        if isinstance(x, int):
            return self.ary[x]
        i, j = x
        return self.ary[i][j]
    def __setitem__(self,x,v):
        i, j = x
        self.saves.append((i, j, self.ary[i][j]))
        self.ary[i][j] = v
class Snake:
    def __init__(self, p, v, goal, s=None, p_start=None, v_start=None):
        self.p = p
        self.v = v
        self.goal = goal
        if s:
            self.s = s
        else:
            self.s = set([p])
        if p_start:
            self.p_start = p_start
        else:
            self.p_start = p
        if v_start:
            self.v_start = v_start
        else:
            self.v_start = v
    def copy(self):
        return Snake(self.p, self.v, self.goal, s=self.s.copy(), p_start=self.p_start, v_start=self.v_start)

class CheckSnake:
    def __init__(self, board):
        self.board = board
        self.visited = set()
        self.marked = set()
    def check(self):
        # True if the snake's head can still reach its start through some choice of pipes.
        snake = self.board.get_snake()
        stack = [(snake.p, snake.v)]
        seen = set(stack)
        while stack:
            p, v = stack.pop()
            if p == snake.p_start and v == snake.v_start:
                return True
            cells = p.get()
            if not cells:
                continue
            for cell in cells:
                dirs = cellToDirection[cell]
                if v not in dirs:
                    continue
                move = next(iter(dirs - {v}))
                nxt = (p + move, -move)
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return False
    def walk(self, p, v):
        if self.snake.p_start == p and self.snake.v_start == v:
            return True
        for cell in p.get():
            move = list(cellToDirection[cell] - {v})[0]
            p_new = p + move
            v_new = -move
            if self.walk_c(p_new,v_new):
                return True
        return False
    def walk_c(self, p, v):
        if (p,v) not in self.marked:
            self.marked.add((p,v))
            if self.walk(p, v):
                self.visited.add((p,v))
        return (p,v) in self.visited
def display_board(board):
    for line in board:
        for c in line:
            if c != None:
                if len(c) == 1:
                    print(list(c)[0],end="")
                elif len(c) == 0:
                    print("?",end="")
                else:
                    print(".",end="")
            else:
                print("#",end="")
        print("")

costs = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def compute_print_time(board):
    cost = 0
    for (i, line) in enumerate(board):
        for (j, c) in enumerate(line):
            if c:
                c = list(c)[0]
                if c in costs:
                    cost += costs[c] * (1 + i + j*1000)
    return cost

all_possible = frozenset(['-','|','L','J','F','7'])

def toSet(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i,j] == '.':
                board[i,j] = frozenset(all_possible)
            elif board[i,j] == '#':
                board[i,j] = None
            else:
                board[i,j] = frozenset([board[i,j]])
    print(board)
    return board

# board = Board(parse())
board = Board(parse())
toSet(board)
display_board(board)
def get_updates():
    updates = set()

    for i in range(len(board)):
        for j in range(len(board[0])):
            updates.add(Position(i,j, board))
    return updates

def compute_snake_goal(board):
    non = 0
    for line in board:
        for c in line:
            if c == None:
                non += 1
    return len(board) * len(board[0]) - non

def snake_mask(board):
    mask = []
    for line in board:
        mask.append(len(line) * [True])

# print(updates)

directions = {
    Vector(0,-1): set(['-', 'F', 'L']),
    Vector(0,1): set(['-','7','J']),
    Vector(-1,0): set(['|','7','F']),
    Vector(1,0): set(['|','L','J'])
}    

directset = frozenset([Vector(0,-1), Vector(0,1), Vector(-1,0), Vector(1,0)])

newCells = {
    frozenset([Vector(0,-1),Vector(0,1)]) : '-',
    frozenset([Vector(-1,0),Vector(0,-1)]): 'J',
    frozenset([Vector(0,-1),Vector(1,0)]): '7',
    frozenset([Vector(-1,0),Vector(0,1)]): 'L',
    frozenset([Vector(0,1),Vector(1,0)]): 'F',
    frozenset([Vector(-1,0),Vector(1,0)]): '|'
}


cellToDirection = {
    '-': frozenset([Vector(0, -1), Vector(0, 1)]),
    'J': frozenset([Vector(-1, 0), Vector(0, -1)]),
    '7': frozenset([Vector(0, -1), Vector(1, 0)]),
    'L': frozenset([Vector(-1, 0), Vector(0, 1)]),
    'F': frozenset([Vector(0, 1), Vector(1, 0)]),
    '|': frozenset([Vector(-1, 0), Vector(1, 0)]),
}


print('')

def checkComplete(board):
    for line in board:
        for c in line:
            if c == '.':
                return False
    return True
DEAD = -1  # snake hit a wall, a mismatched pipe, or closed a loop too early

def advance_snake(snake):
    # Walk the snake through every decided cell ahead of it.
    # Returns DEAD, or len(snake.s) once it stops at an undecided cell / closes the full loop.
    while True:
        p_cells = snake.p.get()
        if not p_cells:
            return DEAD
        if len(p_cells) != 1:
            return len(snake.s)
        dirs = cellToDirection[next(iter(p_cells))]
        if snake.v not in dirs:
            return DEAD
        move = next(iter(dirs - {snake.v}))
        snake.p += move
        snake.v = -move
        if snake.p in snake.s:
            if snake.p == snake.p_start and len(snake.s) == snake.goal:
                return snake.goal
            return DEAD
        snake.s.add(snake.p)

def spread_snake(p, v, seen=set()):
    toExplore = set([(p,v)])
    while True:
        pc, vc = toExplore.pop()
        new_seen = seen.copy()
        new_seen.add(pc)
        p_cells = p.get()
        if not p_cells or len(p_cells) == 1:
            continue
        # dirs = cellToDirection[next(iter(p_cells))]
        for d in p_cells:
            dirs = cellToDirection[d]
            if vc not in dirs:
                continue
            move = next(iter(dirs - {snake.v}))
            pc += move
            vc = -move
            
            
        snake.s.add(snake.p)

def updateBoard(board, updates):
    # Propagate constraints and advance the snake.
    # Returns DEAD on contradiction, otherwise the snake length.
    snake = board.get_snake()
    while len(updates) != 0:
        # display_board(board)
        start = updates.pop()
        if start.get() == None or len(start.get()) == 1:
            continue
        blocked = set()
        incoming = set()
        all_positions = set()
        # print('')
        for direction in directions:
            new = start + direction
            isymbols = directions[direction]
            value = new.get()
            # print(value)
            if value == None:
                blocked.add(direction)
            elif value <= isymbols:
                incoming.add(direction)
            elif value <= (all_possible - isymbols):
                blocked.add(direction)
            all_positions.add(new)
        if len(incoming) > 2 or len(blocked) > 2:
            return DEAD
        possible = set(start.get())
        for option in newCells:
            if bool(incoming - option) or bool(blocked - (directset - option)):
                possible.discard(newCells[option])
        if len(possible) == 0:
            return DEAD
        if start.get() != possible:
            updates |= all_positions
            start.set(frozenset(possible))
        snakeLength = advance_snake(snake)
        if snakeLength == DEAD or snakeLength == snake.goal:
            return snakeLength
    return advance_snake(snake)

choice_log = {}
bestSnake = 0
counter = 0
def isValid(board, updateSet):
    global choice_log, bestSnake, counter
    snakeGoal = board.get_snake().goal
    snakeLength = updateBoard(board, updateSet)
    if snakeLength == DEAD:
        return DEAD
    if snakeLength > bestSnake:
        bestSnake = snakeLength
        print(f"New Snake Length {snakeLength}/{snakeGoal}")
    if snakeLength == snakeGoal:
        print('snake achieved')
        return snakeLength
    counter += 1
    if counter % 1000 == 0:
        CS = CheckSnake(board)
        if not CS.check():
            return DEAD
    p = board.get_snake().p
    c = p.get()
    maxSnakeLength = 0
    position = (p.i, p.j)
    if position in choice_log:
        priority = [x[0] for x in sorted(choice_log[position].items(), key=lambda item: item[1], reverse=True)]
        new_c = []
        for choice in priority:
            for x in c:
                if x == choice:
                    new_c.append(x)
            
        for x in c:
            if x not in new_c:
                new_c.append(x)
        c = new_c
    for x in c:
        board.save()
        
        board[position] = frozenset([x])
        relook = set(p + d for d in directset)
        snakeLength = isValid(board, relook)
        if snakeLength == snakeGoal:
            return snakeLength
        if snakeLength > maxSnakeLength:
            maxSnakeLength = snakeLength
        if position not in choice_log:
            choice_log[position] = {}
        # if x not in choice_log[position]:
        choice_log[position][x] = snakeLength
        board.unsave()
    return maxSnakeLength

DIR_NAMES = {Vector(-1,0): 'U', Vector(1,0): 'D', Vector(0,-1): 'L', Vector(0,1): 'R'}

def fmt_side(p, v, prefix, idx):
    # e.g. n0(2,0)U : node 0's cell (2,0), edge leaves it upward
    return f"{prefix}{'?' if idx is None else idx}{p}{DIR_NAMES.get(v, v)}"

class Edge:
    def __init__(self):
        self.sides = []
    def add_side(self, s):
        if len(self.sides) < 2:
            self.sides.append(s)
    def check_side(self, qs):
        for s in self.sides:
            if s[0] == qs[0] and s[1] == qs[1]:
                return True
        return False
    def size(self):
        return len(self.sides)
    def __repr__(self):
        return "Edge[" + ", ".join(fmt_side(p, v, 'n', nid) for p, v, nid in self.sides) + "]"
class Edges(list):
    def __init__(self,l):
        super().__init__(l)
    def new(self):
        l = len(self)
        self.append(Edge())
        return l
    def find_by_side(self,qs,create=True):
        for (i,e) in enumerate(self):
            if e.check_side(qs):
                return i
        if create:
            return self.new()
    def __repr__(self):
        return "\n".join(f"e{i}: {x!r}" for i, x in enumerate(self))
class Node:
    def __init__(self):
        self.sides = []
        self.weight = 0
    def add_side(self, s):
        self.sides.append(s)
    def check_side(self, qs):
        for s in self.sides:
            if s[0] == qs[0] and s[1] == qs[1]:
                return True
        return False
    def size(self):
        return len(self.sides)
    def inc_weight(self):
        self.weight += 1
    def __repr__(self):
        return f"Node[{self.weight} cells, deg {self.size()}: " + ", ".join(fmt_side(p, v, 'e', eid) for p, v, eid in self.sides) + "]"
class Nodes(list):
    def __init__(self,l):
        super().__init__(l)
    def new(self):
        l = len(self)
        self.append(Node())
        return l
    def find_by_side(self,qs,create=True):
        for (i,e) in enumerate(self):
            if e.check_side(qs):
                return i
        if create:
            return self.new()
    def __repr__(self):
        return "\n".join(f"n{i}: {x!r}" for i, x in enumerate(self))


def explore_board(board):
    # Nodes are collapsed patches of undecided cells; edges are collapsed chains of
    # decided pipes. Every side is (node cell, direction from it into the edge, id),
    # so an edge stores no pipe cells, only the two node sides it joins.
    # Returns (nodes, edges), or DEAD if the board can't be one loop.
    nodes = Nodes([])
    edges = Edges([])
    cell_to_node = {}   # undecided cell -> node id, so a patch is only flooded once (10)
    end_owner = {}      # (node cell, dir) -> edge id discovered at that side
    cancelled = set()   # edges found to be the other half of an already traced edge (11)
    edge_cells = set()  # decided cells passed through by edge traces (12)
    snake = board.get_snake()
    toExploreEdges = set()
    toExploreNodes = set([(snake.p, None, None)])  # (node cell, dir into edge, arriving eid)
    while True:
        if len(toExploreNodes) > 0:
            p, v, eid = toExploreNodes.pop()
            if p in cell_to_node:
                # edge arrived at a node that's already flooded; that node discovered this
                # same edge from its end as eid2, so keep eid and drop eid2 (10, 11)
                nid = cell_to_node[p]
                eid2 = end_owner[(p, v)]
                edges[eid].add_side((p, v, nid))
                nodes[nid].sides = [(sp, sv, eid if se == eid2 else se) for (sp, sv, se) in nodes[nid].sides]
                cancelled.add(eid2)
                continue
            nid = nodes.new()
            if eid is not None:
                edges[eid].add_side((p, v, nid))
                nodes[nid].add_side((p, v, eid))
                end_owner[(p, v)] = eid
            cell_to_node[p] = nid
            nodes[nid].inc_weight()
            to_check = [p]
            while len(to_check) != 0:
                pcur = to_check.pop()
                for d in directset:
                    np = pcur + d
                    npv = np.get()
                    if not npv:
                        continue
                    elif len(npv) > 1:
                        if np not in cell_to_node:
                            cell_to_node[np] = nid
                            nodes[nid].inc_weight()
                            to_check.append(np)
                    elif -d in cellToDirection[next(iter(npv))]:
                        if eid is not None and pcur == p and d == v:
                            continue  # the edge we arrived on
                        new_eid = edges.new()
                        edges[new_eid].add_side((pcur, d, nid))
                        nodes[nid].add_side((pcur, d, new_eid))
                        end_owner[(pcur, d)] = new_eid
                        toExploreEdges.add((np, -d, new_eid))
        elif len(toExploreEdges) > 0:
            p, v, eid = toExploreEdges.pop()
            if eid in cancelled:
                continue
            p_cells = p.get()
            if not p_cells:
                return DEAD  # ran into # or off the board
            if len(p_cells) == 1:
                dirs = cellToDirection[next(iter(p_cells))]
                if v not in dirs:
                    return DEAD  # pipe doesn't accept the side we entered from (13)
                edge_cells.add(p)
                move = next(iter(dirs - {v}))
                toExploreEdges.add((p + move, -move, eid))
            else:
                toExploreNodes.add((p, v, eid))
        else:
            break
    # every open cell must be in a node or on an edge, otherwise there's a
    # separate closed loop or a cut-off region (12)
    if len(cell_to_node) + len(edge_cells) < snake.goal:
        return DEAD
    # renumber edges without the cancelled duplicates
    remap = {}
    kept = Edges([])
    for i, e in enumerate(edges):
        if i not in cancelled:
            remap[i] = len(kept)
            kept.append(e)
    for n in nodes:
        n.sides = [(sp, sv, remap[se]) for (sp, sv, se) in n.sides]
    return nodes, kept

def find_pathway_to(p, v, nid, sides, edges, board, side_lookup=None):
    # Enter node cell p from side v (v points back to where we came from).
    # Returns every pathway from here to one of the unused node sides in `sides`:
    # [(cell, pipe), ..., (end cell, exit dir, eid)]
    po = p.get()
    if not po or len(po) == 1:
        return []  # wall / off board (8), or a cell already used by a path or an edge
    if side_lookup is None:  # built once per search, then passed down
        side_lookup = {(sp, sv): se for (sp, sv, se) in sides}
    all_pathways = []
    for c in po:
        dirs = cellToDirection[c]
        if v not in dirs:
            continue  # pipe doesn't connect to where we came from (4)
        move = next(iter(dirs - {v}))
        board.save(snake=False)
        board[p.i, p.j] = frozenset([c])  # board cells are frozensets (6)
        if (p, move) in side_lookup:
            # pipe exits through an unused side of this node: pathway ends here (2, 3)
            all_pathways.append([(p, c), (p, move, side_lookup[(p, move)])])
        else:
            for pathway in find_pathway_to(p + move, -move, nid, sides, edges, board, side_lookup):  # (5)
                all_pathways.append([(p, c)] + pathway)  # record the chosen pipe (7)
        board.unsave()
    return all_pathways

def get_action_total(actions):
    # each action is [start side, (cell, pipe)..., end side]
    tot = 0
    for action in actions:
        tot += len(action) - 2
    return tot  # (10)

def dest_node(side, edges, nodes):
    # (node id, side index in that node) at the other end of the edge leaving through this side
    p, v, eid = side
    for (sp, sv, snid) in edges[eid].sides:
        if not (sp == p and sv == v):
            for (i, (np, nv, _)) in enumerate(nodes[snid].sides):
                if np == sp and nv == sv:
                    return (snid, i)

def solve_node(nid, node, nodes, edges, board):
    # Find every way to pair up this node's sides with paths that cover all its cells.
    # Each action is [(start dest node, its side index), (cell, pipe)..., (end dest node, its side index)].
    # Returns {sorted tuple of (dest, dest) pairs: actions}
    solutionList = [(frozenset(node.sides), [])]  # (16)
    validConnections = {}
    dest_of = {side: dest_node(side, edges, nodes) for side in node.sides}  # look each up once
    while len(solutionList) != 0:
        usides, actions = solutionList.pop(-1)
        if len(usides) == 0:
            if get_action_total(actions) == node.weight:  # cell count, not sides (11)
                # tuple not frozenset: two paths can join the same pair of nodes
                validConnections[tuple(sorted(tuple(sorted((a[0], a[-1]))) for a in actions))] = actions
            continue
        # put the paths chosen so far on the board so new paths can't overlap them (9),
        # and undo it in the same step so save/unsave always pair up (14)
        board.save(snake=False)
        for action in actions:
            for (q, c) in action[1:-1]:
                board[q.i, q.j] = frozenset([c])
        new_usides = set(usides)
        start = new_usides.pop()
        p, v, eid = start
        for pathway in find_pathway_to(p, v, nid, new_usides, edges, board):
            end_side = pathway[-1]
            # the end side is used up too (17); one new state per pathway (15)
            action = [dest_of[start]] + pathway[:-1] + [dest_of[end_side]]
            solutionList.append((frozenset(new_usides - {end_side}), actions + [action]))  # (13)
        board.unsave()
    return validConnections

def find_pair(choice, f):
    for p in choice:
        a, b = p
        if a == f:
            return b
        if b == f:
            return a

def build_opposite(nodes, edges):
    # (nid, side index) -> (dest nid, dest side index) at the other end of that side's edge (2)
    opposite = {}
    for nid, node in enumerate(nodes):
        for k, side in enumerate(node.sides):
            opposite[(nid, k)] = dest_node(side, edges, nodes)
    return opposite

class EdgeUnion:
    # Union-find over edges with undo. Each pair in a node's pairing joins two edges;
    # joining two edges that are already connected closes a loop.
    # An edge is named by its smaller end: min(end, opposite[end]).
    def __init__(self, opposite):
        self.opposite = opposite
        self.parent = {}
        self.history = []
        self.pairs_done = 0
    def edge(self, end):
        return min(end, self.opposite[end])
    def find(self, x):
        while self.parent.get(x, x) != x:
            x = self.parent[x]
        return x
    def checkpoint(self):
        return (len(self.history), self.pairs_done)
    def rollback(self, cp):
        n, self.pairs_done = cp
        while len(self.history) > n:
            del self.parent[self.history.pop()]
    def add_pairing(self, pairing, edge_count):
        # False if any pair closes a loop before it's the very last pair of the whole loop
        for (a, b) in pairing:
            ra, rb = self.find(self.edge(a)), self.find(self.edge(b))
            self.pairs_done += 1
            if ra == rb:
                if self.pairs_done != edge_count:
                    return False
            else:
                self.parent[ra] = rb
                self.history.append(ra)
        return True

def neighbours_ok(nid, node_solutions, decided, uf, edge_count):
    # every undecided neighbour of nid must still have a pairing that doesn't close an early loop
    for other in uf.neighbours[nid]:
        if decided[other] is not None:
            continue
        found = False
        for pairing in node_solutions[other]:
            cp = uf.checkpoint()
            ok = uf.add_pairing(pairing, edge_count)
            uf.rollback(cp)
            if ok:
                found = True
                break
        if not found:
            return False
    return True

def solve_nodes(node_solutions, edge_count, opposite, loc=(0,0), dest=(0,0), seen=None, decided=None, uf=None):
    # loc = (nid, sidx): we are entering node nid through its side sidx.
    # Returns the list of chosen pairings (one key per node), or False.
    # seen / decided / uf are shared and undone on the way back instead of copied each step.
    if decided is None:
        decided = [None] * len(node_solutions)
        seen = set()
        uf = EdgeUnion(opposite)
        uf.neighbours = [set() for _ in node_solutions]
        for (a, _), (b, _) in opposite.items():
            if a != b:
                uf.neighbours[a].add(b)
    nid, sidx = loc
    already = decided[nid] is not None
    decisions = [decided[nid]] if already else list(node_solutions[nid])

    seen.add(loc)  # count the side we're entering now (5)
    for decision in decisions:
        # pairings are stored by destination, so look up where this side's edge comes from (2),
        # in the key (the pairs), not the value (the paths) (1)
        new_loc = find_pair(decision, opposite[loc])
        if new_loc is None:  # (6)
            continue
        if new_loc != dest and new_loc in seen:
            continue
        cp = uf.checkpoint()
        if not already:
            # prune now: reject a pairing that closes a smaller loop anywhere
            if not uf.add_pairing(decision, edge_count) or not neighbours_ok(nid, node_solutions, decided, uf, edge_count):
                uf.rollback(cp)
                continue
            decided[nid] = decision
        if new_loc == dest:
            if len(seen) == edge_count:  # (4, 5)
                return decided.copy()
        else:
            result = solve_nodes(node_solutions, edge_count, opposite, loc=new_loc, dest=dest, seen=seen, decided=decided, uf=uf)
            if result:
                return result
        if not already:
            decided[nid] = None
        uf.rollback(cp)
    seen.discard(loc)
    return False
    # for side in sides:
    #     p, v, eid = side
    #     po = p.get()
    #     board.save()
    #     for c in po:
    #         p.set(c)
    #         dirs = cellToDirection[c]
    #         move = next(iter(dirs - {v}))
    #         np = p + move
    #         nv = move
    #         find_pathway_to(p,v,nid, sides, edges, board)
    #     board.unsave()
    
    
    # return solve_node_rec(nid, sides, edges)
              
# print(compute_snake_goal(board))
board.setup_snake(Snake(Position(0,0,board), Vector(0,1), compute_snake_goal(board)))
updateBoard(board,get_updates())
# board.setup_snake(Snake())
nodes, edges = explore_board(board)
node_solutions = []
for (nid, node) in enumerate(nodes):
    node_solutions.append(solve_node(nid, node, nodes, edges, board))
    print(f"-{nid}")
tot = 1
tott = 0    
for i in node_solutions:
    print(i)
    tot *= len(i)
    tott += len(i)
for i in node_solutions:
    print(len(i))
print(tot)
decisions = solve_nodes(node_solutions, len(edges), build_opposite(nodes, edges))  # (4)
if decisions is False:
    print("no solution found")
else:
    for i in range(len(node_solutions)):
        decision = decisions[i]
        for action in node_solutions[i][decision]:  # each path through node i
            board.apply(action[1:-1])  # drop the two (dest node, side) ends, keep (cell, pipe)
display_board(board)
# print(nodes)
# print(edges)
# print(len(nodes),len(edges))
# result = isValid(board,get_updates())
# print(result)
# display_board(board)
# print(board.get_snake().p, board.get_snake().v, board.get_snake().s)
print(compute_print_time(board.ary))
# decisions = [updateBoard(board, updates)]
# updateBoard(board, get_updates())
# display_board(board)
# updateBoard(board, get_updates())
# display_board(board)
# for i in board:
#     print(i)
# print(decisions[min(decisions.keys())])
# print(decisions[-1])
# while decisions[-1] != {}:
#     if decisions[-1] == None:
#         decisions.pop(-1)
#         board.unsave()
#         continue
    
#     dpos = min(decisions[-1].keys())
#     if len(decisions[-1][dpos]) == 0:
#         decisions.pop(-1)
#         board.unsave()
#         continue
#     board.save()
#     dval = decisions[-1][dpos].pop()
#     dpos.set(dval)
#     decisions.append(updateBoard(board,set([dpos]),decisions[-1]))
#     for i in decisions:
#         print(i)
#     display_board(board)
#     print('')
# display_board(board)
# def count_unknown(board):
#     cnt = 0
#     for line in board:
#         for c in line:
#             if c == '.':
#                 cnt += 1
#     return cnt

# def copy(board):
#     copied = []
#     for line in board:
#         copied.append(line.copy())
#     return copied

# dlook = {
#     '|': (Vector(-1,0),Vector(1,0)),
#     '-': (Vector(0,-1),Vector(0,1)),
#     'F': (Vector(0,1),Vector(1,0)),
#     '7': (Vector(0,-1),Vector(1,0)),
#     'L': (Vector(-1,0),Vector(0,1)),
#     'J': (Vector(-1,0),Vector(0,-1))
# }

# display_board(board)

# class BoardProblem:
#     def __init__(self, s, board):
#         self.s = s
#         self.board = board
#     def find_solution(self):
#         self.required_marked = count_unknown(self.board)
#         print(f"required marked {self.required_marked}")
#         self.marked = 0
#         self.visitedStack = []
#         self.savedBoard = []
#         self.maxMarked = 0
#         return self.explore(self.s)
#     def display_boards(self):
#         for board in self.savedBoard:
#             display_board(board)
#             print('')
#     def explore(self,p):
#         if self.marked > self.maxMarked:
#             self.maxMarked = self.marked
#             print(self.maxMarked)
#         if p == self.s and self.required_marked == self.marked:
#             return True
#         if p in self.visitedStack:
#             return False
#         if p.get() == '.':
#             self.marked += 1
#             self.visitedStack.append(p)
#             # self.savedBoard.append(copy(self.board))
#             for s in dlook:
#                 p.set(s)
#                 for v in dlook[s]:
#                     if self.explore(p + v):
#                         return True
#                 p.set('.')
#             self.visitedStack.pop(-1)
#             # self.savedBoard.pop(-1)
#             self.marked -= 1
#             return False
#         else:
#             if p.get() == '#' or p.get() == None:
#                 return False
#             result = [False, False]
#             for (i,v) in enumerate(dlook[p.get()]):
#                 ap = p + v
#                 otherValue = ap.get()
#                 if otherValue:
#                     self.visitedStack.append(p)
#                     if otherValue == '.':
#                         if self.explore(ap):
#                             result[i] = True
#                     elif otherValue in dlook:
#                         for av in dlook[otherValue]:
#                             if ap + av == p and self.explore(ap):
#                                 result[i] = True
#                     self.visitedStack.pop(-1)
#                 else:
#                     return False
#             return result[0] and result[1]

# BP = BoardProblem(Position(0,0,board),board)
# BP.find_solution()
# BP.display_boards()
# display_board(board)
# print(compute_print_time(board))