
def quicksort(a):
    if len(a) <= 1:
        return a

    p = a[0]
    left = []
    right = []

    for i in a[1:]:
        if i < p:
            left.append(i)
        else:
            right.append(i)

    return quicksort(left) + [p] + quicksort(right)


a = [5, 3, 8, 1, 2]
print(quicksort(a))
