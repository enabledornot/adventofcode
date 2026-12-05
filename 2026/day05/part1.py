from functools import cache

def parse():
    with open('input.txt','r') as f:
        return f.read().replace('[','').replace(']','').replace('\n','').split(" ")

def i(v):
    try:
        return int(v)
    except:
        return None

def to_oct(value):
    newVal = 0
    base = 1
    while value != 0:
        newVal += (value % 8) * base
        base *= 10
        value = value // 8
    return newVal

def apply(value, button):
    if len(button) == 1:
        return value * 10 + i(button[0])
    if button == 'bksp':
        return value // 10
    if button == 'oct':
        return to_oct(value)
    if button[0] == '*':
        return i(button[1:]) * value
    if button[0] == '/':
        return value // i(button[1:])
    if button[1:3] == "->":
        a = i(button[0])
        b = i(button[3])
        return int(str(value).replace(str(a),str(b)))
    print(f"error {button}")
    
@cache
def get_all(buttons, value=0, remaining=3):
    print(f"{remaining}-{value}")
    if remaining == 0:
        return set([value])
    possible_values = set()
    for button in buttons:
        r = apply(value, button)
        possible_values |= get_all(buttons, r, remaining=remaining-1)
    return possible_values
  
# print(to_oct(100))
    
buttons = parse()
print(buttons)
all = get_all(tuple(buttons))
print(all)
print(sorted(all))
print(sum(all))