def heap_sort(v):
    comp = troc = 0

    def heapify(n, i):
        nonlocal comp, troc
        maior = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n:
            comp += 1
            if v[l] > v[maior]:
                maior = l

        if r < n:
            comp += 1
            if v[r] > v[maior]:
                maior = r

        if maior != i:
            v[i], v[maior] = v[maior], v[i]
            troc += 1
            heapify(n, maior)

    n = len(v)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        v[i], v[0] = v[0], v[i]
        troc += 1
        heapify(i, 0)

    return comp, troc
