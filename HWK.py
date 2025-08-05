upper=(int(input("enter upper number: ")))
lower=(int(input("enter lower number: ")))
l=list(range(lower,upper+1))
print (l)
for x in range (upper+1-lower):
    y=((l[x])**2)
    print (y)
    if y%2==0:
        print("even")
    else:
        print ("odd")
    