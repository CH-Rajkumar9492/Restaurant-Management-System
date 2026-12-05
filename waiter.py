from order import order_list as ol
def cancel_order(order_id):
    found=False
    for id in ol:
        if(id.order_id==order_id):
            found=True
            for item,quantity in id.order_item_list:
                item.quantity=item.quantity+quantity
            ol.remove(id)
            print("Order cancelled successfully!")
            break
    if not found:
        print("Order not found!")
def find_order(order_id):
    found=False
    for id in ol:
        if(id.order_id==order_id):
            found=True
            print("Order Id:",id.order_id)
            print("Customer Name:",id.customer.name)
            print("Order Items:")
            for item,quantity in id.order_item_list:
                print(f"Food Item: {item.name}, Quantity: {quantity}, Price: {item.price}, Total Price: {item.price * quantity}")
            break
    if not found:
        print("Order not found!")
def update_order(order_id):
    found=False
    for id in ol:
        if(id.order_id==order_id):
            found=True
            print("Current Order Items:")
            for item,quantity in id.order_item_list:
                print(f"Food Item: {item.name},quantity: {quantity},Prcie: {item.price},Total price: {item.price*quantity}")
            food_item = int(input("Enter the food ID to update: "))
            quantity = int(input("Enter the new quantity: "))
            for item, old_quantity in id.order_item_list:
                if item.item==food_item:
                    if(quantity<=0):
                        print("Pleasse enter a valid quantity")
                    elif(quantity<=item.quantity+old_quantity):
                        item.quantity=item.quantity+old_quantity-quantity
                        id.order_item_list.remove((item,old_quantity))
                        id.order_item_list.append((item,quantity))
                        print("Order updated successfully!")
                    else:
                        print("Insufficient stock available!")
                    break
            else:
                print("Food item not found in the order!")
    if not found:
        print("Order not found!")