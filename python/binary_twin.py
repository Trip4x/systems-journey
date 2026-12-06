for n in range(16):
    bits = ""
    while n > 0:                     # run while something is left to pack
        remainder = n % 2            # the leftover sweet: 0 or 1
        bits = str(remainder) + bits # new digit goes in FRONT
        n = n // 2                   # the packets become the new pile
    print(bits)
print('')