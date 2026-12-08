def annotate(garden):
    if garden == []:
        return []
    if not all([n == len(garden[0]) for n in [len(g) for g in garden]]):
        raise ValueError("The board is invalid with current input.")
    
    mat = [list(g) for g in garden]
    m = "".join(g for g in garden)
    if not set(m).issubset({' ', '*'}):
        raise ValueError("The board is invalid with current input.")
           
    i_max,j_max = len(mat),len(mat[0])
    idxi = [-1,0,1,-1,1,-1,0,1]
    idxj = [-1,-1,-1,0,0,1,1,1]
    for i in range(i_max):
        for j in range(j_max):
            val = 0
            for n in range(len(idxi)):
                if i + idxi[n] < i_max and i + idxi[n] >= 0 and j + idxj[n] < j_max and j + idxj[n] >= 0:
                    if mat[i+idxi[n]][j+idxj[n]] == "*":
                        val += 1
            if mat[i][j] != "*" and val > 0:
                mat[i][j] = str(val)
    return ["".join(m for m in mat[i]) for i in range(i_max)]
