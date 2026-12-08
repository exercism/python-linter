'''OCR number func
'''
DICT = {
    '     |  |': '1',
    ' _  _||_ ': '2',
    ' _  _| _|': '3',
    '   |_|  |': '4',
    ' _ |_  _|': '5',
    ' _ |_ |_|': '6',
    ' _   |  |': '7',
    ' _ |_||_|': '8',
    ' _ |_| _|': '9',
    ' _ | ||_|': '0'
}
def convert(input_grid):
    '''input : list, outpit: list'''
    if len(input_grid)%4 != 0:
        raise ValueError('Number of input lines is not a multiple of four')
    if any([len(row)%3 != 0 for row in input_grid]):
        raise ValueError('Number of input columns is not a multiple of three')

    result = []

    #split to chunk of 4 line
    chunk = [input_grid[line:line+4] for line in range(0,len(input_grid),4)]

    #process the chunk
    for line1,line2,line3,line4 in chunk:
        line_num = []
        for i in range(0,len(line1),3):
            line_num.append(DICT.get(line1[i:i+3]+line2[i:i+3]+line3[i:i+3],'?'))
            print(line_num)
        result.append(''.join(line_num))
        print(result)
    return ','.join(result)