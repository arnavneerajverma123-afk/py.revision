n=int(input("enter no. of rows"))
no=1
for i in range(n):
    for j in range(i+1):
        print(no,end=" ")
        no=no+1
    print()