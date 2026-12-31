n = 8
board = []
def solve(r):
    if r == n:
        print(board)
        return True
    for c in range(n):
        if all(c != x and abs(c-x) != r-i
               for i, x in enumerate(board)):
            board.append(c)
            if solve(r+1):
                return True
            board.pop()
    return False
solve(0)
