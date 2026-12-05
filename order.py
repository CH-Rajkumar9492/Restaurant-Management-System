import menu
order_list=[]

class Order:
    def __init__(self, order_id, customer, food_item, quantity):
        self.order_id = order_id
        self.customer = customer
        self.food_item = food_item
        self.quantity = quantity
        self.order_item_list=[]
    def place_order(self):
        while True:
            print("Menu:")
            menu.display_menu()
            food_item = int(input("Enter the food ID to order: "))
            quantity = int(input("Enter the quantity: "))
            found=False
            for item in menu.menu:
                if item.item == food_item:
                    found = True

                    if quantity <= 0:
                        print("Please enter a valid quantity.")
                    elif quantity <= item.quantity:
                        #self.food_item = item
                        # self.quantity = quantity

                        item.quantity -= quantity
                        self.order_item_list.append((item, quantity))

                        print("Order placed successfully!")
                    else:
                        print("Insufficient stock available!")

                    break
            if not found:
                print("Food item not found!")
            more_order = input("Do you want to order more items? (yes/no): ")
            if more_order.lower() != "yes":
                break
def display_orders():
    print("\n========== Order details ==========")
    if(len(order_list)==0):
        print("No orders found.")
    else:
        for i in range(len(order_list)):
            print(f"order{i+1}:")
            print("Order ID:", order_list[i].order_id)
            print("Customer Name:", order_list[i].customer.name)
            print("Customer Phone:", order_list[i].customer.phone)
            print("Customer Table Number:", order_list[i].customer.tablenumber)
            for item, quantity in order_list[i].order_item_list:
                print(f"Food Item: {item.name}, Quantity: {quantity}, Price: {item.price}, Total Price: {item.price * quantity}")
            print("============== Grant Total Price:")
            print(sum(item.price * quantity for item, quantity in order_list[i].order_item_list))