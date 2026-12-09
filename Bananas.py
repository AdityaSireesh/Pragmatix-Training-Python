piles = [312884470]
h = 312884469

def total(c):
    s = 0
    for i in piles:
        s += (i + c - 1) / c
    return s

l = 1
r = max(piles)
while l <= r:
    m = (l + r) // 2
    x = total(m)
    if x > h:
        l = m + 1
    elif x == h:
        print(m + 1)
    else:
        r = m - 1
print(m)