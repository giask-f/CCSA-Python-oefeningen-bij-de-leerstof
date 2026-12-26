def bubble_sort(a):
    n = len(a)
    aantal = 0
    for i in range(0,n-1):
        for j in range(n-1, i, -1):
            aantal += 1
            if a[j-1] > a[j]:
                getal1 = a[j-1]
                getal2 = a[j]
                a[j-1] = getal2
                a[j] = getal1
        print(a)
    print(f"Voor een rij van lengte {n} werd het if-statement {aantal} keer uitgevoerd")


if __name__ == "__main__":
    a = [int(_) for _ in input().split()]
    bubble_sort(a)


