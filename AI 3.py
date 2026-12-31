from collections import deque
a, b, target = map(int, input("Enter jug sizes and target: ").split())
q = deque([(0, 0)])
seen = set()
while q:
    x, y = q.popleft()
    if (x, y) in seen:
        continue
    seen.add((x, y))
    print(x, y)
    if x == target or y == target:
        print("Target Reached")
        break
    q.extend([(a,y), (x,b), (0,y), (x,0),
              (max(0,x-(b-y)), min(b,x+y)),
              (min(a,x+y), max(0,y-(a-x)))])
