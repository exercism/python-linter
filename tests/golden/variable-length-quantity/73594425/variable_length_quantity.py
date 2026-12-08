def encode(numbers):
    encoded = []
    for n in numbers:
        if not (0 <= n <= 0xFFFFFFFF):
            raise ValueError("value out of 32-bit unsigned integer range")
        
        # 0 单独处理
        if n == 0:
            encoded.append(0x00)
            continue
        
        # 从低位到高位切分 7bit 组
        chunks = []
        while n > 0:
            chunks.append(n & 0x7F)
            n >>= 7
        
        # 反转成大端顺序，除最后一组外都设置续位标志（bit7 = 1）
        chunks.reverse()
        for i in range(len(chunks) - 1):
            chunks[i] |= 0x80
        
        encoded.extend(chunks)
    return encoded


def decode(bytes_):
    decoded = []
    current_value = 0
    
    for byte in bytes_:
        current_value = (current_value << 7) | (byte & 0x7F)
        # 最高位为 0 → 当前数字解析完成
        if (byte & 0x80) == 0:
            if current_value > 0xFFFFFFFF:
                raise ValueError("decoded value exceeds 32-bit unsigned integer range")
            decoded.append(current_value)
            current_value = 0
    
    # 遍历完所有字节仍未遇到结束位 → 序列不完整
    if bytes_ and (bytes_[-1] & 0x80):
        raise ValueError("incomplete sequence")
    
    return decoded
