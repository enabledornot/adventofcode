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
            return board[self.i][self.j]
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

def display_board(board):
    for line in board:
        print("".join(line))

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
            if c in costs:
                cost += costs[c] * (1 + i + j*1000)
    return cost

board = parse()
display_board(board)

updates = set()

for i in range(len(board)):
    for j in range(len(board[0])):
        updates.add(Position(i,j, board))

print(updates)

directions = {
    Vector(0,-1): ['-', 'F', 'L'],
    Vector(0,1): ['-','7','J'],
    Vector(-1,0): ['|','7','F'],
    Vector(1,0): ['|','L','J']
}    

newCells = {
    (Vector(0,-1),Vector(0,1)) : '-',
    (Vector(-1,0),Vector(0,-1)): 'J',
    (Vector(0,-1),Vector(1,0)): '7',
    (Vector(-1,0),Vector(0,1)): 'L',
    (Vector(0,1),Vector(1,0)): 'F',
    (Vector(-1,0),Vector(1,0)): '|'
}
print('')

while len(updates) != 0:
    # print(len(updates))
    start = updates.pop()
    if start.get() != '.':
        continue
    blocked = set()
    incoming = set()
    all_positions = set()
    for direction in directions:
        new = start + direction
        isymbols = directions[direction]
        value = new.get()
        if value in isymbols:
            incoming.add(direction)
        elif value != '.' or value == None:
            blocked.add(direction)
        all_positions.add(new)
    if len(incoming) == 2 or len(blocked) == 2:
        # print('happen')
        if len(blocked) == 2:
            for d in directions:
                if d not in blocked:
                    incoming.add(d)
        incoming = tuple(sorted(incoming))
        start.set(newCells[(incoming[0],incoming[1])])
        updates |= all_positions
display_board(board)
print(compute_print_time(board))