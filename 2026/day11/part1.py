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
program = parse()
r = eval_program(program, 2026)
print(r)