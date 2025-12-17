def merge_sort(v):
    comp = troc = 0

    def merge(esq, dir):
        nonlocal comp, troc
        res = []
        i = j = 0
        while i < len(esq) and j < len(dir):
            comp += 1
            if esq[i] <= dir[j]:
                res.append(esq[i])
                i += 1
            else:
                res.append(dir[j])
                j += 1
                troc += 1
        res.extend(esq[i:])
        res.extend(dir[j:])
        return res

    def sort(lst):
        if len(lst) <= 1:
            return lst
        mid = len(lst) // 2
        return merge(sort(lst[:mid]), sort(lst[mid:]))

    v[:] = sort(v)
    return comp, troc
