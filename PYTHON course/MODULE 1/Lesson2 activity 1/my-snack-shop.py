snack_name   = "Fries"    # str   
price        = 100.0      # float 
quantity     = 10         # int   
is_available = True       # bool  

print( " snack_name: " , snack_name , " data type of snack " , type(snack_name))  
print(" price: " , price , " just take it no discount " ,  type(price)) 
print(" Quantity: " , quantity , " Quantity " , type(price)) 
print(" in stock " , is_available , type(is_available))  

totalprice = price * quantity
print(totalprice)
price = price+120
print(price)
quantity = quantity * 2
print(quantity)

checkprice = price>2
print(checkprice)
quantcheck = quantity>5
print(quantcheck)
cheprice = price==1.5
print(cheprice)

shopname = "quick" + "bites"
print(shopname)
opname= len(shopname)
print(opname)

print(shopname[0])

x=5
y=10
print("before",x,y)

temp = x
x = y
y = temp
print("after",x,y)
