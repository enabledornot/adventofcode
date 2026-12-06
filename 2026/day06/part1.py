import heapq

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
print(connections)
corners = []
for connection in connections:
    if len(connections[connection]) == 2:
        corners.append(connection)


numbers = [(0,a) for a in corners]
seen = set(corners)
# heapq.heapify(numbers)
while len(numbers) != 1:
    dist, light = numbers.pop(0)
    seen.add(light)
    for other in connections[light]:
        if other not in seen:
            numbers.append((dist+1, other))
            seen.add(other)
print(numbers)