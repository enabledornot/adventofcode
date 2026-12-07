def read_cord(cord):
    # print(cord)
    a, b = cord.split(',')
    # print(a,b)
    return (int(a),int(b))

def between(cx,cy):
    return ((cx[0] + cy[0]) // 2, (cx[1] + cy[1]) // 2)

def parse():
    with open('input.txt','r') as f:
        instructions = f.read().split('\n')
    location_info = {}
    for instruction in instructions:
        insplit = instruction.split(" ")
        point = insplit[0]
        parsed = {}
        if len(insplit) < 3:
            continue
        if insplit[1:3] == ['is', 'at']:
            parsed = {'abs': (read_cord(insplit[3]))}
        elif insplit[1:3] == ['is', 'between']:
            parsed = {'bet': (insplit[3], insplit[5])}
        elif insplit[1] == 'is' and insplit[3] == 'from':
            parsed = {'rel': (read_cord(insplit[2]), insplit[4])}
        else:
            print(f"error {instruction}")
        if point not in location_info:
            location_info[point] = {}
        location_info[point] |= parsed
    return location_info

def find_cord(location_info, find):
    loc_i = location_info[find]
    if 'abs' in loc_i:
        return loc_i['abs']
    elif 'rel' in loc_i:
        adj, point = loc_i['rel']
        x_pos = find_cord(location_info, point)
        my_pos = (x_pos[0] + adj[0], x_pos[1] + adj[1])
    elif 'bet' in loc_i:
        x, y = loc_i['bet']
        x_pos = find_cord(location_info, x)
        y_pos = find_cord(location_info, y)
        my_pos = between(x_pos, y_pos)
    loc_i['abs'] = (my_pos)
    return my_pos
location_info = parse()
print(location_info)
print(find_cord(location_info, 'SHOVEL'))