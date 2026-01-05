#!/usr/bin/env python3

def read_bin_file(path):
    with open(path, "rb") as f:
        return f.read() 

def read_file(path):
    with open(path, "r") as f:
        return f.read() 

def compress(seq, threshold = 10):
    if not seq:
        return ""

    result = []
    current = seq[0]
    count = 1

    for ch in seq[1:]:
        if ch == current:
            count += 1
        else:
            if count > threshold:
                result.append(f"{current}{count}")
            else:
                result.append(current * count)
            current = ch
            count = 1

    # handle last run
    if count > threshold:
        result.append(f"{current}{count}")
    else:
        result.append(current * count)

    return "".join(result)

