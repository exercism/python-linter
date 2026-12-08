def can_chain(dominoes):
    pass


from collections import Counter


def can_chain(dominoes):
    if not dominoes:
        return []

    stones = [tuple(d) for d in dominoes]

    # In a closed chain every number appears an even number of times
    # (each number joins two halves). This rules out most failures quickly.
    counts = Counter(n for stone in stones for n in stone)
    if any(c % 2 for c in counts.values()):
        return None

    def extend(chain, remaining):
        if not remaining:
            return chain if chain[-1][1] == chain[0][0] else None

        end = chain[-1][1]
        tried = set()
        for i, (a, b) in enumerate(remaining):
            if (a, b) in tried:  # identical stone already tried at this step
                continue
            tried.add((a, b))
            rest = remaining[:i] + remaining[i + 1:]
            for stone in {(a, b), (b, a)}:
                if stone[0] == end:
                    result = extend(chain + [stone], rest)
                    if result:
                        return result
        return None

    # The chain is a cycle, so any stone can be first, and a reversed chain
    # is also valid, so its orientation can be fixed.
    return extend([stones[0]], stones[1:])