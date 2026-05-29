def tr(n,num):
    if n > num:
        return
    print(n)
    tr(n+1,num)

n=int(input("Enter n to print 1 to n: "))
tr(1,n)