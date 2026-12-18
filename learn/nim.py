from functools import lru_cache

@lru_cache(maxsize=None)
def can_win(stones, moves= (1,2,3)):
    if stones == 0:
        return False
    return any(not can_win(stones - k, moves) for k in moves if k <= stones)

losing = [n for n in range(1,51) if not can_win(n)]
print('losing positions, moves 1, 2, 3:', losing)

losing2 = [n for n in range(1,51) if not can_win(n, (1,3,4))]
print('losing positions, moves 1,3,4:', losing2)
