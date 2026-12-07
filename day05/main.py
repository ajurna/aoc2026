from collections import defaultdict, deque
from itertools import product

class Append:
    def __init__(self, digit):
        self.digit = str(digit)

    def __add__(self, inp):
        return int(str(inp)+ self.digit)
    def __repr__(self) -> str:
        return f'[{self.digit}]'
class Multiply:
    def __init__(self, digit):
        self.digit = int(digit)
    def __add__(self, inp):
        return int(inp)*self.digit
    def __repr__(self) -> str:
        return f'[*{self.digit}]'

class Divide:
    def __init__(self, digit):
        self.digit = int(digit)
    def __add__(self, inp):
        return int(inp)//self.digit
    def __repr__(self) -> str:
        return f'[/{self.digit}]'
class Replace:
    def __init__(self, src, dest):
        self.src = str(src)
        self.dest = str(dest)
    def __add__(self, inp):
        return int(''.join([x if x != self.src else self.dest for x in str(inp)]))
    def __repr__(self) -> str:
        return f'[{self.src}->{self.dest}]'
class Octal:
    def __add__(self, inp):
        return int(oct(int(inp))[2:])
    def __repr__(self) -> str:
        return '[oct]'
class BackSpace:
    def __add__(self, inp):
        try:
            return int(str(inp)[:-1])
        except ValueError:
            return 0
    def __repr__(self) -> str:
        return '[bksp]'


buttons = []
with open("input") as f:
    data = f.read().strip().split(" ")
    for b in data:
        if '*' in b:
            buttons.append(Multiply(b[2:-1]))
        elif '/' in b:
            buttons.append(Divide(b[2:-1]))
        elif '->' in b:
            split = b.split('->')

            buttons.append(Replace(split[0][1:], split[1][:-1]))
        elif b == '[oct]':
            buttons.append(Octal())
        elif b == '[bksp]':
            buttons.append(BackSpace())
        else:
            buttons.append(Append(b[1:-1]))

solutions = set()
s2 = defaultdict(list)
for i in range(1,4):
    for combo in product(buttons, repeat=i):
        number = 0
        for c in combo:
            number = c + number
        s2[number].append(combo)
        if number not in solutions:
            solutions.add(number)
            # print(number, combo)
print('Part 1:', sum(solutions))

queue = deque([0])
found = set()
while queue:
    item = queue.popleft()
    for b in buttons:
        result = b + item
        if result >= 10000:
            continue
        if result not in found:
            found.add(result)
            queue.append(result)
print('Part 2:', sum(found))
