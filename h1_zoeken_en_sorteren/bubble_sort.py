def bubble_sort(a):
    n = len(a)
    for i in range(0,n-2):
        for j in range(n-1, i+1, -1):
            if a[j-1] > a[j]:
                getal1 = a[j-1]
                getal2 = a[j]
                a[j-1] = getal2
                a[j] = getal1


if __name__ == "__main__":
    a = [int(_) for _ in input().split()]
    bubble_sort(a)


