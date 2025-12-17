def bubble_sort(v):
    comp = troc = 0
    n = len(v)
    for i in range(n):
        for j in range(0, n - i - 1):
            comp += 1
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                troc += 1
    return comp, troc
