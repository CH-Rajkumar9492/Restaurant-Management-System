from order import order_list as ol
def generateBill(order_id):
    found=False
    for id in ol:
        if (id.order_id == order_id):
            found=True
            grant_total=0
            print("\n============================= BILL ===========================")
            print(f"{'Order ID':<15}{'Customer Name':<20}{'Food name':<20}{'Food Price':<15}{'Quantity':<15}{'Total Price':<15}")
            # Generate bill for the specified order
            for item, quantity in id.order_item_list:
                total_price = item.price * quantity
                grant_total += total_price
                print(f"{id.order_id:<15}{id.customer.name:<20}{item.name:<20}{item.price:<15}{quantity:<15}{total_price:<15}")
            print("===============================================================")
            print(f"{'Grant Total:':<85}{grant_total:<15}")

    if found==False:
        print("Order ID not found!")