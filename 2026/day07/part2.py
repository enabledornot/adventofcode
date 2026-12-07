import pulp

def read_cord(cord):
    # print(cord)
    a, b = cord.split(',')
    # print(a,b)
    return (int(a),int(b))

def between(cx,cy):
    return ((cx[0] + cy[0]) // 2, (cx[1] + cy[1]) // 2)

def to(cx, cy):
    d0 = cy[0] - cx[0]
    d1 = cy[1] - cx[1]
    return (cy[0] + d0, cy[1] + d1)

def handle_der(location_info, point, value):
    outerA, outerB = value
    if outerA not in location_info:
        location_info[outerA] = {}
    pon = (outerB, point)
    if 'pon' not in location_info[outerA]:
        location_info[outerA]['pon'] = []
    location_info[outerA]['pon'].append(pon)
    
    if outerB not in location_info:
        location_info[outerB] = {}
    pon = (outerA, point)
    if 'pon' not in location_info[outerB]:
        location_info[outerB]['pon'] = []
    location_info[outerB]['pon'].append(pon)

def handle_rel(location_info, point, value):
    cord, label = value
    if label not in location_info:
        location_info[label] = {}
    rel = ((cord[0]*-1, cord[1]*-1), point)
    if 'rel' not in location_info[label]:
        location_info[label]['rel'] = []
    location_info[label]['rel'].append(rel)
        

def parse():
    with open('input.txt','r') as f:
        instructions = f.read().split('\n')
    location_info = {}
    for instruction in instructions:
        insplit = instruction.split(" ")
        point = insplit[0]
        parsed = {}
        action = ''
        if len(insplit) < 3:
            continue
        if insplit[1:3] == ['is', 'at']:
            action = 'abs'
            value = (read_cord(insplit[3]))
        elif insplit[1:3] == ['is', 'between']:
            action = 'bet'
            value = (insplit[3], insplit[5])
            handle_der(location_info, point, value)
        elif insplit[1] == 'is' and insplit[3] == 'from':
            action = 'rel'
            value = (read_cord(insplit[2]), insplit[4])
            handle_rel(location_info, point, value)
        else:
            print(f"error {instruction}")
            continue
        if point not in location_info:
            location_info[point] = {}
        if action not in location_info[point]:
            location_info[point][action] = []
        location_info[point][action].append(value)
    return location_info

class LpVars:
    def __init__(self):
        self.vars = {}
    def get(self, v):
        if v not in self.vars:
            self.vars[v] = (pulp.LpVariable(f"{v}_x", lowBound=None, cat="Integer"), pulp.LpVariable(f"{v}_y", lowBound=None, cat="Integer"))
        return self.vars[v]
    def get_val(self,v):
        gett = self.get(v)
        return (int(gett[0].varValue), int(gett[1].varValue))

def parse_alt():
    with open('input.txt','r') as f:
        instructions = f.read().split('\n')
    # location_info = {}
    prob = pulp.LpProblem('big_example', pulp.LpMinimize)
    vs = LpVars()
    for instruction in instructions:
        insplit = instruction.split(" ")
        point = insplit[0]
        parsed = {}
        action = ''
        if len(insplit) < 3:
            continue
        if insplit[1:3] == ['is', 'at']:
            action = 'abs'
            value = read_cord(insplit[3])
            prob += value[0] == vs.get(point)[0]
            prob += value[1] == vs.get(point)[1]
        elif insplit[1:3] == ['is', 'between']:
            action = 'bet'
            value = (insplit[3], insplit[5])
            prob += (vs.get(value[0])[0] + vs.get(value[1])[0]) == 2 * vs.get(point)[0]
            prob += (vs.get(value[0])[1] + vs.get(value[1])[1]) == 2 * vs.get(point)[1]
            # handle_der(location_info, point, value)
        elif insplit[1] == 'is' and insplit[3] == 'from':
            action = 'rel'
            value = (read_cord(insplit[2]), insplit[4])
            prob += vs.get(value[1])[0] + value[0][0] == vs.get(point)[0]
            prob += vs.get(value[1])[1] + value[0][1] == vs.get(point)[1]
            # handle_rel(location_info, point, value)
        else:
            print(f"error {instruction}")
            continue
        # if point not in location_info:
        #     location_info[point] = {}
        # if action not in location_info[point]:
        #     location_info[point][action] = []
        # location_info[point][action].append(value)
    return prob, vs

def find_cord(location_info, find, depth=1, prev=set()):
    if find in prev:
        return
    if depth == 0:
        return
    if find not in location_info:
        return
    loc_i = location_info[find]
    if 'abs' in loc_i:
        return loc_i['abs'][0]
    if 'rel' in loc_i:
        for rel_act in loc_i['rel']:
            adj, point = rel_act
            x_pos = find_cord(location_info, point, depth=depth-1, prev=prev | {find})
            if x_pos:
                my_pos = (x_pos[0] + adj[0], x_pos[1] + adj[1])
                loc_i['abs'] = [my_pos]
                return my_pos
    if 'bet' in loc_i:
        for bet_act in loc_i['bet']:
            x, y = bet_act
            x_pos = find_cord(location_info, x, depth=depth-1, prev=prev | {find})
            y_pos = find_cord(location_info, y, depth=depth-1, prev=prev | {find})
            if x_pos and y_pos:
                my_pos = between(x_pos, y_pos)
                loc_i['abs'] = [my_pos]
                return my_pos
    if 'pon' in loc_i:
        for pon_act in loc_i['pon']:
            x, y = pon_act
            x_pos = find_cord(location_info, x, depth=depth-1, prev=prev | {find})
            y_pos = find_cord(location_info, y, depth=depth-1, prev=prev | {find})
            if x_pos and y_pos:
                my_pos = to(x_pos, y_pos)
                loc_i['abs'] = [my_pos]
                return my_pos
    if 'pon' in loc_i and 'rel' in loc_i:
        for pon_act in loc_i['pon']:
            p_x, p_y = pon_act
            for rel_act in loc_i['rel']:
                adj, point = rel_act
                if p_y == point:
                    print('hit')
                    return
                    x_pos = find_cord(location_info, p_x, depth=depth-1, prev=prev | {find})
                    if x_pos:
                        my_pos = (x_pos[0] + 2*adj[0], x_pos[1] + 2*adj[1])
                        loc_i['abs'] = [my_pos]
                        return my_pos
    # loc_i['abs'] = (my_pos)
    # return my_pos
# location_info = parse()




# # print(location_info)
# new_finds = set()
# points = set()
# for d in range(20):
#     found = 0
#     not_found = 0
#     for p in location_info:
#         np = find_cord(location_info, p, depth=d)
#         if np:
#             points.add(np)
#             found += 1
#             if p not in new_finds:
#                 # print(p)
#                 new_finds.add(p)
#         else:
#             not_found += 1
    # print(found, not_found)
# for p in location_info:
    # print(p, location_info[p])

# location_info['XXX']



prob, vs = parse_alt()
prob.solve(pulp.PULP_CBC_CMD(msg=True))
all_solved = {v.name: v.varValue for v in prob.variables()}
# print(all_solved)
# points = set()
# for v in vs.vars:
#     points.add(vs.get_val(v))
print(vs.get_val('X'))
# minX = min([x[0] for x in points])
# maxX = max([x[0] for x in points])
# minY = min([x[1] for x in points])
# maxY = max([x[1] for x in points])
# print(sorted(points))    

# def check_x(xpos):
#     if xpos == 'X':
#         print('yas')
    
# for p in location_info:
#     for k in location_info[p]:
#         if k == 'bet':
#             p0, p1 = location_info[p][k]
#             check_x(p0)
#             check_x(p1)
#         elif k == "rel":
#             _, p1 = location_info[p][k]
#             check_x(p1)
# zoom_out = 1
# for i in range(minX//zoom_out,maxX//zoom_out):
#     for j in range(minY//zoom_out,maxY//zoom_out):
#         done = False
#         for x in range(zoom_out):
#             for y in range(zoom_out):
#                 p = (i*zoom_out + x, j*zoom_out + y)
#                 if p in points:
#                     print("#",end='')
#                     done = True
#                     break
#             if done == True:
#                 break
#         if done == False:
#             print(" ",end="")
#         # p = (i,j)
#         # if p in points:
#         #     print("#",end='')
#         # else:
#         #     print(" ",end="")
#     print("")