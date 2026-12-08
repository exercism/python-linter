def find_anagrams(word, candidates):
    base = sorted(word.lower())
    result = []
    for cand in candidates:
        cand_low = cand.lower()
        if cand_low == word.lower():
            continue  # 不能是它本身
        if sorted(cand_low) == base:
            result.append(cand)
    return result
    pass
