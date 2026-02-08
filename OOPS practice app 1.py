class Address:
  
  def __init__(self, street , city , pincode):
    self.street=street
    self.city=city
    self.pin=pincode
  
  def print_address(self):
    print("The address is ",self.street,self.city,self.pin)

  
class FoodItem:

  def __init__(self,name ,price):
    self.name =name 
    self.price=price

  def __str__(self):
    return f'[{self.name}]-$[{self.price}]'

class Menu:
  def __init__(self):
    self.items=[]
  def add_item(self,food_item):
    self.items.append(food_item)
  def show_menu(self):
    for i in self.items:
      print(i)

class Restaurent:

  def __init__(self,name,menu_object):
    self.resName=name
    self.menuObj=menu_object
    self.__revenue=0
  def show_restaurant_menu(self):
    self.menuObj.show_menu() #Aggregation 
  
  def receive_payment(self,amount): #setter 
    self.__revenue+=amount

  def show_revenue(self): #getter 
    return self.__revenue

class Vendor:

  def __init__(self, name , phone , res_object):
    self.venName=name 
    self.venPhone=phone
    self.resObj=res_object
  
  def login(self):
    print("Vendor ",self.venName,"is logged in")
  
  def manage_business(self):
    print("Restaurent name is ",self.resObj.resName)
    print("Restaurent phone number is ",self.venPhone)
    self.resObj.show_restaurant_menu()


class  Cart:
  def __init__(self):
    self.cart_items=[]
    self.total_cost=0
  
  def __add__(self,food_item_object):
    self.cart_items =self.cart_items+[food_item_object.name] #operator overloading 
    self.total_cost+=food_item_object.price
  
  def show_cart_items(self):
    print(self.cart_items)
  
  def show_total_cost(self):
    print(self.total_cost)
 
    

class Customer:

  def __init__(self,name,phone,address_object,cart_object):
    self.custName=name
    self.custPhone=phone
    self.custAddressObj=address_object

  def viewProfile(self):
    print("Customer name is ",self.custName)
    print("Customer phone number is ",self.custPhone)
    self.custAddressObj.print_address()


  def add_to_cart(self,food_item):
    self.cart_object+=food_item

f1=FoodItem("Pizza",100)
f2=FoodItem("Burger",50)
f3=FoodItem("Biryani",150)

m1=Menu()
m1.add_item(f1)
m1.add_item(f2)
m1.add_item(f3)

r1=Restaurent("KFC",m1)
v1=Vendor("Sasi","9876543210",r1)

a1=Address("strrt-1","guntur",522438)
c1=Cart()
cus1=Customer("siddu","987678989",a1,c1)

#cus1.viewProfile() Tested ok

v1.login()
v1.manage_business()

c1+f2
v1.resObj.receive_payment(f2.price)
v1.resObj.show_revenue()
c1.show_cart_items()
c1.show_total_cost()
c1+f3
v1.resObj.receive_payment(f3.price)
v1.resObj.show_revenue()