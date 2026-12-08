from math import sqrt

def parse():
    with open('input.txt','r') as f:
        data = f.read().split('\n')
    return data[0].split(': ')[-1], int(data[1].split(': ')[-1]), int(data[2].split(': ')[-1])

def get_base(pos):
    return int((sqrt(1 + 8*pos) - 1) // 2)

def undo_base(base):
    return int((base * (base + 1)) // 2)

def get_offset(pos):
    base = get_base(pos)
    return pos - undo_base(base)

def get_position(seed, pos):
    if pos < len(seed):
        return pos
    base = get_base(pos - len(seed))
    offset = get_offset(pos - len(seed))
    # print(base,offset)
    return get_position(seed, 2*base - offset)

def get_value(seed, pos):
    position = get_position(seed,pos)
    # print(position)
    return seed[position]

seed, start, length = parse()
start += 100000000000000
print(seed)
for i in range(start-1, start+length-1):
    print(f"{get_value(seed, i)}", end="")
    # print(get_position(seed,i))
print("")