from functools import lru_cache
from itertools import combinations

def total(basket):
    counts = [0] * 5
    for book in basket:
        counts[book - 1] += 1

    price = {
        1: 800,
        2: 1520,
        3: 2160,
        4: 2560,
        5: 3000,
    }

    @lru_cache(maxsize=None)
    def dp(a, b, c, d, e):
        if a == 0 and b == 0 and c == 0 and d == 0 and e == 0:
            return 0
        min_cost = float('inf')
        avail = []
        if a>0: avail.append(0)
        if b>0: avail.append(1)
        if c>0: avail.append(2)
        if d>0: avail.append(3)
        if e>0: avail.append(4)

        for size in range(1, len(avail)+1):
            for group in combinations(avail, size):
                na, nb, nc, nd, ne = a,b,c,d,e
                for idx in group:
                    if idx == 0: na -=1
                    elif idx ==1: nb -=1
                    elif idx ==2: nc -=1
                    elif idx ==3: nd -=1
                    elif idx ==4: ne -=1
                cost = price[size] + dp(na, nb, nc, nd, ne)
                if cost < min_cost:
                    min_cost = cost
        return min_cost

    return dp(*counts)
