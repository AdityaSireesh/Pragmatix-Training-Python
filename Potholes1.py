def find_path(i, j, path):
    if i < 0 or j < 0 or i >= m or j >= n:
        return False
    if l[i][j] == 0:
        return False
    if i == m-1 and j == n-1:
        print(path)
        return True
    
    if find_path(i+1, j, path+"D"):
        return True
    if find_path(i, j+1, path+"R"):
        return True
    return False
    
    
l = [
     [1, 1, 1, 1],
     [1, 1, 0, 1],
     [0, 1, 1, 1],
     [1, 0, 1, 1]
    ]
m = len(l)
n = len(l[0])
find_path(0, 0, "")