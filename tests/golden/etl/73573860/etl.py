def transform(legacy_data):
    results = dict()
    for letter_score, letter_group in legacy_data.items():
        for letter in letter_group:
            results[letter.lower()] = letter_score
    return results
        
