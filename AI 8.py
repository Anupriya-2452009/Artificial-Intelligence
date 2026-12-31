from itertools import permutations
d=[[0,10,15,20],
   [10,0,35,25],
   [15,35,0,30],
   [20,25,30,0]]
for p in permutations(range(1,4)):
    path=(0,)+p+(0,)
    cost=sum(d[path[i]][path[i+1]]for i in range(4))
    if 'best'not in globals()or cost<best:
        best,route=cost,path
print("path",route)
print("minimum code:",best)
