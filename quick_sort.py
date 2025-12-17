def quick_sort(v):
    comp = troc = 0

    def sort(low, high):
        nonlocal comp, troc
        if low < high:
            p = partition(low, high)
            sort(low, p - 1)
            sort(p + 1, high)

    def partition(low, high):
        nonlocal comp, troc
        pivot = v[high]
        i = low - 1
        for j in range(low, high):
            comp += 1
            if v[j] <= pivot:
                i += 1
                v[i], v[j] = v[j], v[i]
                troc += 1
        v[i + 1], v[high] = v[high], v[i + 1]
        troc += 1
        return i + 1

    sort(0, len(v) - 1)
    return comp, troc
