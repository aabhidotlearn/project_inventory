#project_inventory

veg=['beetroot','brinjal','bottleguard','carrot','cucumber','cabbage','cauliflower','tomato',
     'potato','mirchi','spinach','onion','drumstick','beans']
quantity=[25,34,23,35,12,14,24,35,36,43,32,41,43,32]
itemquant=[0,0,0,0,0,0,0,0,0,0,0,0,0,0]
price=[60,30,40,35,45,30,10,50,67,65,20,47,53,54]
costprice=[55,25,35,30,40,25,8,45,65,60,18,45,50,50]
soldquant=[]
revenue=[]
username=[]
userphno=[]
profit=[]

#for cart

while True:
     print("1.customer interface")
     print("2.owner interface")
     print("3.exit")
     c=int(input("choose one option among above(1/2/3):"))
     if c==3:
         print("closing shop...")
         print("Thank You")
         break  
     
     if c==1:
         cart=[]
         cartqty=[]
         cartprice=[]
         while True:
         
          print("1.add to cart")
          print("2.remove from cart")
          print("3.view cart")
          print("4.modify cart")
          print("5.billing")
          print("6.exit")
          a=int(input("enter a number among them: "))
          if a==1:  
               while True:
                    print("add items to cart")
                    item=input("enter a item:")
                    if item==" " or item=="ok":
                         break
                    if item in veg:
                         qty=float(input("enter how much quantity:"))
                         idx=veg.index(item)
                         
                         if qty<quantity[idx]:
                              
                              cart.append(item)
                              cartqty.append(qty)
                              sp=qty*price[idx]
                              cartprice.append(sp)
                              quantity[idx]=quantity[idx]-qty
                              itemquant[idx]=itemquant[idx]+qty
                              print("item added successfully")
                              
                                   
                         else:
                              print("out of stock")
                    else:
                         print(item,"not available")
          if a==2:
               while True:
                    item=input("enter item to remove from cart: ")
                    if item==" " or item=='ok':
                         break
                    if item in cart:
                         idx=cart.index(item)
                         cart.remove(item)
                         cartqty.pop(idx)
                         cartprice.pop(idx)
                         print("item removed successfully")
                    else:
                         print(item,"not in cart")
          if a==3:
               
               for i in zip(cart,cartqty):
                    print(i)
          if a==4:
               while True:
                    
                    rep=input("do you want to replace or change quantity(replace/changequant): ")
                    if rep==" " or rep=="ok":
                         break
                    if rep=="replace":
                         print(cart)
                         print(cartqty)
                         item=input("enter item:")
                         idx=cart.index(item)
                         cart.remove(item)
                         cartqty.pop(idx)
                         cartprice.pop(idx)
                         itemquant[idx]=0
                    if rep=="changequant":
                         print(cart)
                         print(cartqty)
                         item=input("enter item:")
                         nqty=float(input("enter new quant:"))
                         idx=cart.index(item)
                         cartqty[idx]=nqty
                         sp=price[idx]*nqty
                         itemquant[idx]=nqty
                         
          if a==5:
               while True:
                    name=input("enter user name:")
                    username.append(name)
                    phno=int(input("enter a number:"))
                    if phno>=6789000000 and phno<=9999999999:
                        
                         userphno.append(phno)
                    
                    
                         print("billing is happening")
                         print('*'*10,'vegetables Bill','*'*10)
                         print("-"*40)
                         for i in zip(cart,cartqty,cartprice):
                              soldquant.append(i)
                              print(f'{i[0]: <15},{i[1]: <15},{i[2]: <15}')
                              
                         print(" "*20,"Total=",sum(cartprice))
                         revenue.append(sum(cartprice))
                         break
                    else:
                        print("enter valid number")
                    
          if a==6:
               print("thankyou for visiting")
               break
             
         

     if c==2:
         while True:
              print("enter to owner interface")
              print("1.add items to inventory")
              print("2.remove item")
              print("3.update item")
              print("4.view inventory")
              print("5.view user details")
              print("6.view report")
              print("7.total revenue")
              print("8.profit per item")
              print("9.exit from owner interface")
             
              b=int(input("choose option among them:"))
              if b==1:
                    while True:
                        item=input("enter item to add to inventory:")
                        if item==" " or item=="ok":
                            
                            break
                        else:
                            veg.append(item)
                            qty=float(input("enter available quantity for item:"))
                            quantity.append(qty)
                            pr=int(input("enter price of item:"))
                            price.append(pr)
                            copr=int(input("enter original price:"))
                            costprice.append(copr)
                            print("item added successfully to veg")
                            
              if b==2:
                  while True:
                       item=input("enter item to remove from veg:")
                       if item==" " or item=="ok":
                            print(veg)
                            break
                       else:
                           idx=veg.index(item)
                           veg.remove(item)
                           quantity.pop(idx)
                           price.pop(idx)
                           costprice.pop(idx)
                           print("item removed from veg")
              if b==3:
                   while True:
                       item=input("enter item to be updated:")
                       if item==" " or item=="ok":
                            break
                       else:
                           idx=veg.index(item)
                           nqty=float(input("enter new quantity:"))
                           quantity[idx]=nqty
                           pr=int(input("enter new price:"))
                           price[idx]=pr
                           copr=int(input("enter new costprice:"))
                           costprice[idx]=copr
                           print("item updated successfully")
              if b==4:
                   print(veg)
                   print(quantity)
                   
              if b==7:
                  #revenue
                  print(revenue)
                  print("total revenue for today is:",sum(revenue))
              if b==5:
                   
                   for i in zip(username,userphno):
                        print(i)
              if b==6:
                  #report
                  print(revenue)
                  print("total revenue:",sum(revenue))
                  for i in zip(veg,soldquant):
                      print(i)
                  
              if b==8:
                  #itemized profit
                  for i in veg:
                      k=veg.index(i)
                      m=((price[k]*itemquant[k])-(costprice[k]*itemquant[k]))
                      profit.insert(k,m)
                      print("item is:",i,"profit is",profit[k])
                            
              if b==9:
                   print("returning to main menu")
                   break
              

