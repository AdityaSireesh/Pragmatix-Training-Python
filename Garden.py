class Node:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

def insert(start, x):
    new = Node(x)
    if start == None:
        return new
    p = start
    while p.next != None:
        p = p.next
    p.next = new
    return start

def reverse(start):
    if start == None or start.next == None:
        return start
    p = start
    q = start.next
    while q != None:
        t = p
        p = q
        q = q.next
        p.next = t
    start.next = None
    return p

def disp(start):
    p = start
    while p != None:
        print(p.val, end=" ")
        p = p.next
    print()

def change(start, x, y):
    p = start
    while p != None:
        if p.val == x:
            p.val = y
            break
        p = p.next

n = 6
l = [101, 102, 105, 103, 104, 106]
swap = [105, 106]
start = None
for i in l:
    start = insert(start, i)
disp(start)
start = reverse(start)
disp(start)
if swap[0] not in l or swap[1] not in l:
    print("No swapping possible")
else:
    change(start, swap[0], swap[1])
    change(start, swap[1], swap[0])
    disp(start)
    