from bisect import bisect_left, bisect_right

def parse():
    with open('input.txt','r') as f:
        lines = f.read().split('\n')[:-1]
    instructions = []
    for line in lines:
        if 'if' in line:
            instruction, condition = line.split(' if ')
        else:
            instruction = line
            condition = ''
        instructions.append((parse_instruction(instruction), parse_equal(condition)))
    return instructions

def try_int(v):
    try:
        return int(v)
    except:
        return v

def parse_instruction(i):
    ndhalf = i.split(' = ')[-1]
    if '+' in ndhalf:
        a, b = ndhalf.split(" + ")
        return (try_int(a), '+', try_int(b))
    elif '-' in ndhalf:
        a, b = ndhalf.split(" - ")
        return (try_int(a), '-', try_int(b))
    else:
        print(f"err {i}")

def parse_equal(i):
    if len(i) == 0:
        return i
    if '<' in i:
        a,b = i.split(" < ")
        return (try_int(a), "<", try_int(b))
    elif '>' in i:
        a,b = i.split(" > ")
        return (try_int(a), ">", try_int(b))
    else:
        print(f"err {i}")

def eval_program(program, init):
    v = {
        "acc": init
    }
    for instruction, condition in program:
        if condition != '':
            if condition[1] == '<':
                if v.get(condition[0],condition[0]) >= v.get(condition[2],condition[2]):
                    continue
            elif condition[1] == '>':
                if v.get(condition[0],condition[0]) <= v.get(condition[2],condition[2]):
                    continue
        if instruction[1] == '+':
            v['acc'] = v.get(instruction[0],instruction[0]) + v.get(instruction[2],instruction[2])
        elif instruction[1] == '-':
            v['acc'] = v.get(instruction[0],instruction[0]) - v.get(instruction[2],instruction[2])
    return v['acc']


class RangeSet:
    def __init__(self):
        self.r = []
    def add(self, v):
        if v == None:
            return
        if not isinstance(v, RangeSetRange):
            v = RangeSetRange(v)
        maxes = [x.max for x in self.r]
        mins = [x.min for x in self.r]
        first = bisect_left(maxes, v.min - 1)
        last = bisect_right(mins, v.max + 1)
        if first < last:
            v = v | self.r[first] | self.r[last - 1]
        self.r[first:last] = [v]
    def __or__(self, other):
        for o in other:
            self.add(o)
        return self
    def __repr__(self):
        return "{" + ", ".join(str(i) for r in self.r for i in range(r.min, r.max + 1)) + "}"
    def __iter__(self):
        for r in self.r:
            yield r
    def __len__(self):
        return sum(r.max - r.min + 1 for r in self.r)
class RangeSetRange:
    def __init__(self, v):
        if isinstance(v, tuple):
            min, max = v
            self.min = min
            self.max = max
        else:
            self.min = v
            self.max = v
    # def split(self, at):
    #     return RangeSetRange((self.min, at - 1), RangeSetRange((at, self.max)))
    def __or__(self, other):
        return RangeSetRange((min(self.min, other.min), max(self.max, other.max)))
    def __add__(self, other):
        return RangeSetRange((self.min + other, self.max + other))
    def __sub__(self, other):
        return RangeSetRange((self.min - other, self.max - other))
    def __lt__(self, x):
        if self.max < x:
            return self, None
        if self.min >= x:
            return None, self
        return RangeSetRange((self.min, x - 1)), RangeSetRange((x, self.max))
    def __gt__(self, x):
        if self.max <= x:
            return self, None
        if self.min > x:
            return None, self
        return RangeSetRange((self.min, x)), RangeSetRange((x + 1, self.max))
    def __neg__(self):
        return RangeSetRange((-self.max, -self.min))
def multi_condition(condition, states):
    true = RangeSet()
    false = RangeSet()
    if condition != '':
        for state in states:
            if condition[1] == '<':
                if condition[0] == 'acc':
                    t, f = state < condition[2]
                elif condition[2] == 'acc':
                    f, t = state > condition[0]
            elif condition[1] == '>':
                if condition[0] == 'acc':
                    f, t = state > condition[2]
                elif condition[2] == 'acc':
                    t, f = state < condition[0]
            true.add(t)
            false.add(f)
        return true, false
    else:
        return states, RangeSet()

def undo_all_states(instruction, states):
    result = RangeSet()
    for state in states:
        if instruction[1] == '+':
            if instruction[0] == 'acc':
                new_result = state - instruction[2]
            elif instruction[2] == 'acc':
                new_result = state - instruction[0]
        elif instruction[1] == '-':
            if instruction[0] == 'acc':
                new_result = state + instruction[2]
            elif instruction[2] == 'acc':
                new_result = -(state - instruction[0])
        result.add(new_result)
    return result

def reverse_eval(program, result):
    states = RangeSet()
    states.add(result)
    for i, (instruction, condition) in enumerate(reversed(program)):
        true, false = multi_condition(condition, states)
        state_ran = undo_all_states(instruction, states)
        true_ran, false_ran = multi_condition(condition, state_ran)
        states = true_ran | false
        print(i)
        # print(sorted(states))
    return len(states)
program = parse()
r = reverse_eval(program, 2026)
print(r)