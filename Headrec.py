def hr(n,nm):
    if n > nm:
        return
    hr(n + 1,nm)
    print(n)

n=int(input("Please Enter n to print 1 to n: "))
hr(2,n)