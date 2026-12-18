from math import isqrt
with open("input") as f:
    seed = f.readline().strip().split(" ")[1]
    start = int(f.readline().strip().split(": ")[1])
    length = int(f.readline().strip().split(": ")[1])

data =seed
iterator = 1
while len(data) < length+start:
    data += data[iterator-1:iterator+iterator-1][::-1]
    # print(data)
    iterator += 1
print("Part 1:", data[start-1:start+length-1])

def char(s, p):                      # p is 1-based, matching "the 60th letter"
    L0 = len(s)
    while p > L0:
        t = p - L0
        N = (isqrt(1 + 8*t) - 1) // 2
        if N*(N+1)//2 < t: N += 1      # strictly less, not <=
        j = t - (N-1)*N//2             # rank 1..N -- no +1
        p = 2*N - j                    # walk back through the reversal
    return s[p-1]
answer = ''.join(char(seed, start + 100_000_000_000_000 + k) for k in range(length))
print("Part 2:", answer)




