def can_chain(dominoes):
    if not dominoes:
        return []

    n = len(dominoes)

    # Build adjacency: for each number, list of (neighbor, domino_index, oriented)
    # oriented = (a, b) means we use the domino as a->b
    from collections import defaultdict

    # Try each domino as the starting piece, in both orientations
    for start_idx in range(n):
        a, b = dominoes[start_idx]
        for start_oriented in [(a, b), (b, a)]:
            used = [False] * n
            used[start_idx] = True
            path = [start_oriented]

            def dfs(current_end, depth):
                if depth == n:
                    return current_end == path[0][0]
                for i in range(n):
                    if used[i]:
                        continue
                    x, y = dominoes[i]
                    if x == current_end:
                        used[i] = True
                        path.append((x, y))
                        if dfs(y, depth + 1):
                            return True
                        path.pop()
                        used[i] = False
                    elif y == current_end:
                        used[i] = True
                        path.append((y, x))
                        if dfs(x, depth + 1):
                            return True
                        path.pop()
                        used[i] = False
                return False

            if dfs(start_oriented[1], 1):
                return path

    return None