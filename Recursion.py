# def mcCarthy(n):
#     if n <= 101:
#         return 91
#     return mcCarthy(n-1) + 1

def mcCarthy(n):
    if n > 100:
        return n - 10
    return mcCarthy(mcCarthy(n+11))

l = [80, 100, 101, 102, 103, 120, 131]
for x in l:
    print(mcCarthy(x))