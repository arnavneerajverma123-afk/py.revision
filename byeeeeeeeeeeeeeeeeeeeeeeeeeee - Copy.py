valid = False
while not valid:
    try:
        n=int(input("Enter a no.:"))
        while n%2==0:
            print("byeeeeeeeeeee")
            n=int(input("Enter a no.:"))
        valid = True
    except ValueError:
        print("Invalid give a no.")