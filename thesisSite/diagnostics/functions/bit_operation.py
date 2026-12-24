def insert_bits(org, ins, start, amount):
    """
    Insert bits into org at bit start.

    :param org:     16 bit register can be int or hex
    :param ins:     The bits which will be inserted into org
    :param start:   Where the first bit will be inserted
    :param amount:  Amount is the number of bits inserted

    :return: byte with bits ins inserted into org
    """

    ins = int(bin(ins << start), 2)

    for x in range(0, amount):
        clear = start + x
        org = org & ~(1 << clear)
    
    val = bin((org | ins))

    return int(val, 2)
