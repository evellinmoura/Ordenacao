def selection_sort(v):
    comp = troc = 0
    n = len(v)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comp += 1
            if v[j] < v[min_idx]:
                min_idx = j
        if min_idx != i:
            v[i], v[min_idx] = v[min_idx], v[i]
            troc += 1
    return comp, troc
