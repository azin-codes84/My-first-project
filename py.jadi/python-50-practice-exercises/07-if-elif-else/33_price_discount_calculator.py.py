price=int (input("Enter the price :"))
if 0<price<20000:
    print ("no discount")
elif 20000<=price<=50000:
    print (price-(price*0.1),"\n","discount=",price*0.1)
else:
    print (price-(price*0.2),"\n","discount=",price*0.2)
