room=['dirty','dirty']
pos=0
while 'dirty' in room:
    if room[pos]=='dirty':
        print("cleaning room",pos)
        room[pos]='clean'
    pos=1-pos
print("both room clean")
