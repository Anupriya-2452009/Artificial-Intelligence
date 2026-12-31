g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':[],'F':[]}
visited=[]
def dfs(n):
    if n not in visited:
        print(n,end=" ")
        visited.append(n)
        for x in g[n]:
            dfs(x)
dfs('A')
