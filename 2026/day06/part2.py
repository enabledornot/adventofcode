import heapq
import random

def parse():
    with open('input.txt') as f:
        lines = f.read().split('\n')
    connections = {}
    
    for line in lines:
        a, bss = line.split('-')
        bss = bss.split(',')
        if a not in connections:
            connections[a] = set()
        for b in bss:
            connections[a].add(b)
            if b not in connections:
                connections[b] = set()
            connections[b].add(a)
    return connections

connections = parse()
corners = []
for connection in connections:
    if len(connections[connection]) == 2:
        corners.append(connection)

def man_dist_to(a, b, coonnections):
    if a == b:
        return 0
    seen = set([a])
    numbers = [(0,a)]
    while True:
        dist, light = numbers.pop(0)
        # seen.add(light)
        for other in connections[light]:
            if other == b:
                return dist + 1
            if other not in seen:
                numbers.append((dist+1, other))
                seen.add(other)
def man_dist(c0,c1):
    return abs(c0[0]-c1[0]) + abs(c0[1]-c1[1])

def begin_middle_max(l):
    return [l[0], random.choice(l[1:-1]), l[-1]]

# def generate_free_cords(coords, connections):
#     for coord in coords:
#         adj = None
#         cnt = 0
#         for connection in connections[coord]:
#             if connection in coords:
#                 cnt += 1
#                 adj = connection
#         if cnt != 4 and cnt > 1:
#             for connection in connections[coord]:
#                 if connection not in coords:
                    
corners = []
for connection in connections:
    if len(connections[connection]) == 2:
        corners.append(connection)

coords = {'1': (47, 30), '2': (29,59), '3': (56,35)}
# coords = {'1': (11,20), '2': (10,22), '3': (12,20)}
deltas = [(1,0),(-1,0),(0,1),(0,-1)]
middles = set()
found_coords = set(coords.values())
while '2026' not in coords:
    sorted_cords = begin_middle_max(sorted(coords.items(), key=lambda item: item[1]))
    # print(sorted_cords)
    
    new_cords = {}
    blocked_d = set()
    for delta in deltas:
        new_cord = (sorted_cords[1][1][0] + delta[0], sorted_cords[1][1][1] + delta[1])
        if new_cord in found_coords:
            continue
        d0 = man_dist(new_cord, sorted_cords[0][1])
        d1 = man_dist(new_cord, sorted_cords[2][1])
        d = (d0,d1)
        if d in new_cords:
            blocked_d.add(d)
            new_cords.pop(d)
        elif d not in blocked_d:
            new_cords[(d0,d1)] = new_cord
    # print('')
    if len(new_cords) == 0:
        # print("error!!!")
        print(len(coords))
        continue
    # print(len(new_cords))
    for adjlight in connections[sorted_cords[1][0]]:
        d0 = man_dist_to(adjlight, sorted_cords[0][0], connections)
        d1 = man_dist_to(adjlight, sorted_cords[2][0], connections)
        d = (d0,d1)
        if d in new_cords:
            coords[adjlight] = new_cords[d]
    # print(coords)
print(coords['2026'])
# numbers = [(0,a) for a in corners]
# seen = set(corners)
# # heapq.heapify(numbers)
# while len(numbers) != 1:
#     dist, light = numbers.pop(0)
#     seen.add(light)
#     for other in connections[light]:
#         if other not in seen:
#             numbers.append((dist+1, other))
#             seen.add(other)
# print(numbers)
