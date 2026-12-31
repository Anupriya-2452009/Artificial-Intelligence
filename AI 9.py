import heapq
g={'A':[('B', 1),('C', 3)],'B':[('D', 2)],'C':[('D', 1)],'D':[]}
h={'A':3,'B':2,'C':1,'D':0}
q=[(h['A'],0,'A')]
while q:
    f,cost,n=heapq.heappop(q)
    if n=='D':
        print("path found,cost:",cost)
        break
    for v,w in g[n]:
        heapq.heappush(q,(cost+w+h[v],cost+w,v))
