def encode(numbers: list[int]) -> list[int]:
    results = []
    
    for num in numbers:
        # filter num with 0x7F (01111111)
        # keeping only the rightmost 7 switches 
        # and setting the leftmost switch to 0 
        # (meaning: this will be the last byte for this number)
        chunks = [num & 0x7F]
        
        # shift num's switches right by 7 spots
        # throwing away the 7 switches we just saved into chunks
        num >>= 7

        # enter loop when there's residual num
        while num > 0:
            # filter num with 0x7F to keep the rightmost 7 switches again
            # 7-switch num or 0x80 (10000000) turns on the leftmost switch to flag "more bytes follow"
            chunks.append((num & 0x7F) | 0x80)
            # shift num's switches right by 7 spots again
            num >>= 7

        # flip chunks so the byte with "more bytes follow" flag comes first
        # final byte comes last
        chunks.reverse()
        results.extend(chunks)
        
    return results

def decode(bytes_: list[int]) -> list[int]:
    results = []        # list of finished numbers
    current = 0         # number currently being assembled
    in_progress = False # track whether we're mid-way through a multi-byte number

    # loop through each byte one at a time
    for byte in bytes_:
        # mark that we've started reading a number
        in_progress = True
        # filter byte with 0x7F (01111111) to keep the 7 rightmost switches
        # current (starting from 0) shifted left by 7 spots
        # combine the two as the current num to be assembled
        current = (current << 7) | (byte & 0x7F)

        # check the leftmost "most bytes follow" switch
        # continue above if not finished
        # append to resuls below if finished
        if (byte & 0x80) == 0:
            # save num into results
            results.append(current)
            # reset current back to 0
            current = 0
            # set in_progress back to False as the number is complete
            in_progress = False

    # check if number is cut off mid-way
    if in_progress:
        raise ValueError("incomplete sequence")

    return results