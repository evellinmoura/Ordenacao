def counting_sort(v):
    troc = 0
    max_val = max(v)
    count = [0] * (max_val + 1)

    for num in v:
        count[num] += 1

    idx = 0
    for i in range(len(count)):
        while count[i] > 0:
            v[idx] = i
            idx += 1
            count[i] -= 1
            troc += 1

    return 0, troc
