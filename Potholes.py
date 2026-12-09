def path(i, j, d):
    if i == m-1 and j == n-1:
        return ""
    if d == 1:
        i += 1
    else:
        j += 1
    if i == m:
        return path(i-1, j, d+1)
    if j == n:
        return path(i, j-1, d+1)
    if l[i][j] == 1:
        s = "D" if d == 1 else "R"
        return s + path(i, j, d)
    else:
        if d == 1:
            i -= 1
        else:
            j -= 1
        return path(i, j, d*-1)
    

l = [
     [1, 1, 1, 1],
     [1, 0, 0, 1],
     [0, 1, 1, 1],
     [1, 0, 1, 1]
    ]
m = len(l)
n = len(l[0])
print(path(0, 0, 1))