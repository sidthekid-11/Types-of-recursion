def di(n,num):
    if(n<1 or n>num):
        return
    print(n)
    di(n - 1,num)
    print(n)
n=int(input("Enter a number: "))
di(n,n)