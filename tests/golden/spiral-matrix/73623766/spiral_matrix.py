def spiral_matrix(size):
    if size <= 0:
        return []
    m = [[None for _ in range(size)] for _ in range(size)]
    v = 1
    x = size
    switch = 0
    z = 0
    r = 0
    c = 0
    assert 0 <= r < size and 0 <= c < size
    while z < x:
        m[r][c] = v
        v +=1
        c +=1
        z +=1
    x -=1
    z = 0
    c -= 1
    while x >0:
        while z < x:
            if switch == 0:
                r +=1
            else:
                r-=1
            m [r][c] = v
            v +=1
            z +=1
        z = 0
        while z <x:
            if switch == 0:
                c -=1
            else:
                c +=1
            m[r][c] = v
            v +=1
            z +=1
        switch = 1-switch
        x -=1
        z = 0
    return m
            