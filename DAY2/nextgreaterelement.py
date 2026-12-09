def dfs(m,i,j):
    r=len(m)
    c=len(m[0])
    if i<0 or j<0 or i>=r or j>=c:
        return False
    if m[i][j]==0:
        return False
    if i==r-1 and j==c-1:
        return True
    m[i][j]=0
    return(
        dfs(m,i,j+1) or
        dfs(m,i+1,j) or
        dfs(m,i,j-1) or
        dfs(m,i-1,j)
    )