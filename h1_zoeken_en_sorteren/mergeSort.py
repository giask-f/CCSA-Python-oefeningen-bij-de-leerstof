def mergeSort(a, begin, einde):
    if begin < einde:
        midden = (begin + einde) // 2
        mergeSort(a,begin,midden)
        mergeSort(a, midden+1, einde)
        merge(a,begin,midden,einde)
    return a

def merge(a, begin, midden, einde):
    i = begin
    j = midden+1
    hulp = [None]* len(a)
    k = i

    while i <= midden and j <= einde:
        if a[i] <= a[j]:
            hulp[k] = a[i]
            i += 1
        else:
            hulp[k] = a[j]
            j += 1
        k += 1

    if i > midden:
        while j <= einde:
            hulp[k] = a[j]
            j += 1
            k += 1
    else:
        while i <= midden:
            hulp[k] = a[i]
            i += 1
            k += 1

    for k in range(begin, einde +1):
        a[k] = hulp[k]
