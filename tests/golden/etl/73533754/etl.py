def transform(legacy_data):
    result = dict()
    for key, values in legacy_data.items():
        for v in values:
            result[v.lower()] = key

    return result
        
