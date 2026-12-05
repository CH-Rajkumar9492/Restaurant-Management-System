import menu
from order import order_list
def add_food():
    food_id=int(input("Enter food id: "))
    food_name=input("Enter food name: ")
    category=input("Enter category: ")
    price=int(input("Enter price: "))
    quantity=int(input("Enter required quantity: "))
    menu.add_food(food_id, food_name,category,price,quantity)
def update_quantity():
    food_id=int(input("Enter food id: "))
    new_quantity=int(input("Enter new quantity: "))
    menu.Update_quantity(food_id,new_quantity)
def delete_food():
    food_id=int(input("Enter food id: "))
    menu.delete_food(food_id)
def view_menu():
    menu.display_menu()
def view_sales():
    total_sales=0
    for order in order_list:
        for item,quantity in order.order_item_list:
            total_sales+=item.price*quantity
    print("\n========== TOTAL SALES ==========")
    print("Total Sales: ₹", total_sales)