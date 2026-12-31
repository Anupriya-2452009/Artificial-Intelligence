from collections import deque
s = input("Enter puzzle: ")
goal = "123456780"
q = deque([s])
seen = {s}
while q:
    s = q.popleft()
    if s == goal:
        print("Solved:", s)
        break
    i = s.index('0')
    for j in [i-3, i+3, i-1, i+1]:
        if 0 <= j < 9 and (i//3 == j//3 or i%3 == j%3):
            a = list(s)
            a[i], a[j] = a[j], a[i]
            t = ''.join(a)
            if t not in seen:
                seen.add(t)
                q.append(t)
