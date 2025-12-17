def shell_sort(v):
    comp = troc = 0
    n = len(v)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = v[i]
            j = i
            while j >= gap:
                comp += 1
                if v[j - gap] > temp:
                    v[j] = v[j - gap]
                    troc += 1
                    j -= gap
                else:
                    break
            v[j] = temp
        gap //= 2
    return comp, troc
