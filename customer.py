customer_list=[]
class Customer:
    def __init__(self, name, phone, tablenumber):
        self.name = name
        self.phone = phone
        self.tablenumber = tablenumber
        customer_list.append(self)

    def display_customer(self):
        print("Customer name:", self.name)
        print("Customer phone number:", self.phone)
        print("Customer table number:", self.tablenumber)
    def display_all_customers(self):
        print("\n========== CUSTOMER DETAILS ==========")
        if(len(customer_list)==0):
            print("No customers found.")
        else:
            for i in range(len(customer_list)):
                print(f"Customer {i+1}:")
                customer_list[i].display_customer()