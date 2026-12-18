dict1 = {'a': 10, 'b': 20}
dict2 = {'c': 30, 'd': 40}

def merge():
    merged = {**dict1, **dict2}
    return merged

print("Merged dictionary:", merge())
