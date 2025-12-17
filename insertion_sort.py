def insertion_sort(v):
    comp = troc = 0
    for i in range(1, len(v)):
        key = v[i]
        j = i - 1
        while j >= 0:
            comp += 1
            if v[j] > key:
                v[j + 1] = v[j]
                troc += 1
                j -= 1
            else:
                break
        v[j + 1] = key
    return comp, troc
