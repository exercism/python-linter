def slices(series, length):
    slices = []
    if not len(series):
        raise ValueError('series cannot be empty')
    if length > len(series):
        raise ValueError('slice length cannot be greater than series length')
    if length == 0:
        raise ValueError('slice length cannot be zero')
    if length < 0:
        raise ValueError('slice length cannot be negative')
    for i in range(0, len(series)-length+1):
        slices.append(series[i:length+i])
    return slices