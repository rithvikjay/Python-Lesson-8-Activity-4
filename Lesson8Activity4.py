a = int(input("Enter value 1"))
b = int(input("Enter value 2"))
c = int(input("Enter value 3"))

avg = (a + b + c)/3
print("avg is " , avg)

if (avg > a and avg > b and avg > c) :
    print("%d is higher then %d , %d , %d" %(avg , a , b ,c))
elif(avg > a and avg > b) :
    print("%d is greater then %d , %d "%(avg , a , b))
elif( avg > c and avg > b) :
    print("%d is greater then %d and %d"%(avg , c , b))
elif (avg > a and avg > c) :
    print ("%d is greater then %d and %d"%(avg , a , c))
elif (avg > a ) :
    print("%d is only greater then %d"%(avg , a))
elif (avg > b ) :
    print("%d is only greater then %d"%(avg , b))
elif (avg > c ) :
    print("%d is only greater then %d"%(avg , c))
else :
    print("Invalid")