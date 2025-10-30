"""
    Create a class
    - Product - name, price
    - Store - [products], [Cashier]
    - Cashier - add_product, remove_product, view_products, add_sale - customer, product
    - Customer - buy_product
"""


class Products:
    def __init__(me, name, price, category):
        me.name = name
        me.price = price
        me.category = category

    def __str__(me):
        return f"{me.name}, {me.price},{me.category}"

class Store:
    def __init__ (me, name, location):
        me.name = name
        me.location = location
        me.products = []
        me.Cashiers = []

    def add_product(me, product):
        me.products.append(product)

    def add_cashier(me, cashier):
        me.Cashiers.append(cashier)

    def get_Products(me):
        return me.Products

    def get__Cashiers(me):
        return me.Cashiers

class Human:
    def __init__ (me, name,):
        me.name = name

    def __str__(me):
        return f"My name is {me.name}"

class Cashier(Human):
    def __init__(me, name, employee_id, store):
        super().__init__(name)
        me.employee_id = employee_id
        me.store = store
        me.sales = []

    def add_product(me, product):
        me.store.add_product(product)
        print(f"{me.name} added {product.name} to the store.")

    def remove_product(me, product):
        for product in me.store.products:
            me.store.products.remove(product)
            print(f"{me.name} removed {product.name} from the store.")

    def view_products(me):
        print(f"{me.name} is viewing products in {me.store.name}:")
        for p in me.store.products:
            print(f"{p}")

    def add_sale(me, customer, product):
        for product in me.store.products:
            customer.buy_product(product)
            me.sales.append((customer, product))
            print(f"{me.name} sold {product.name} to {customer.name}.")
        
class Customer(Human):
    def __init__(me, name):
        super().__init__(name)
        me.products_bought = []

    def buy_product(me, product):
        me.products_bought.append(product)
        print(f"{me.name} bought {product.name} for {product.price}.")

    def get_products_bought(me):
        return me.products_bought


store_one = Store("Roban", "Nsukka")

product_one = Products("Beauty Fair", 2000, "Cosmetics")
Product_two = Products("Pure Bliss", 500, "Provision")
Product_three = Products("Harpic", 3000, "Toiletries")

Cashier_one = Cashier("Ngozi",234, store_one)
Cashier_two = Cashier("Cynthia",349, store_one)

Cashier_one.add_product(product_one)
Cashier_two.add_product(Product_two)
Cashier_one.add_product(Product_three)

store_one.add_cashier(Cashier_one)
store_one.add_cashier(Cashier_two)

customer_one = Customer("John")
customer_two = Customer("Jane")

Cashier_one.add_sale(customer_one, product_one)
Cashier_two.add_sale(customer_two, Product_two)

print("John's Purchases:")
for p in customer_one.get_products_bought():
    print(p)

print("Jane's Purchases:")
for p in customer_two.get_products_bought():
    print(p)

print("Store Products:")
Cashier_one.view_products()









    
    








