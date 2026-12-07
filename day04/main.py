from itertools import combinations, permutations, product, takewhile, filterfalse, cycle

with open("input01") as f:
    data = [l.strip() for l in f.readlines()]
# test input
#data = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

def find_code_old(code):
    letters = set(code)
    if '?' in code:
        letters.remove('?')
    if len(letters) == 0:
        return 1
    idx_to_chk = [x for x, y in enumerate(code) if y != '?']
    for l in range(len(letters), len(code) + 1):
        # for test in filterfalse(lambda x: len(set(x)) != len(letters), product(letters, repeat=l)):
        for test in product(letters, repeat=l):
            if len(set(test)) != len(letters):
                continue
            # for test in product(letters, repeat=l):
            if all(code[idx] == test[idx%len(test)] for idx in idx_to_chk):
                return len(test)
def find_code(code):
    known = [(idx, l) for idx, l in enumerate(code) if l != '?']
    letters = set(code)
    letters.discard('?')
    if len(known) == 0:
        return 1
    for length in range(len(letters), len(code) + 1):
        ch = {}
        for idx, letter in known:
            fixed_idx = idx % length
            if ch.get(fixed_idx) is None or ch[fixed_idx] == letter:
                ch[fixed_idx] = letter
            else:
                break
        else:
            return length

# result = 0
# for c in data:
#     result += find_code(c)
# print(result)

print(find_code(''.join(data)))



