#CUSTOMER DETAILS
from menu import display_menu, Update_quantity, delete_food
from customer import Customer, customer_list
import order as o
from billing import generateBill
import waiter as wtr
import admin
import manager
import menu
import order
import waiter


#Customer menu
def customer_menu():
    customer1=None
    while True:
            print("\n========== CUSTOMER MENU ==========")
            print("1. Register Customer")
            print("2. View Food Menu")
            print("3. Search Food")
            print("4. Place Order")
            print("5. Generate Bill")
            print("6. Exit")
            choice = input("Enter your choice (1-6): ")
            if choice =="1":
                name = input("Enter customer name: ")
                phone = input("Enter phone number: ")
                valid=False
                while(len(phone) != 10 or not phone.isdigit()):
                    print("Invalid phone number. Please enter a 10-digit phone number.")
                    phone = input("Enter phone number: ")
                table_number = int(input("Enter table number: "))
                customer1 = Customer(name, phone, table_number)
                print("Customer registered successfully!")
            elif choice =="2":
                menu.display_menu()
            elif choice =="3":
                food_name=input("enter name of the food: ")
                menu.search_food(food_name)

            elif choice == "4":
                if customer1 is None:
                    print("Please register customer first!")
                else:
                    order_id = max((order.order_id for order in o.order_list), default=0) + 1
                    new_order = o.Order(order_id, customer1, None, 0)
                    o.order_list.append(new_order)
                    new_order.place_order()
            elif choice =="5":
                order_id=int(input("enter oder id: "))
                generateBill(order_id)
            elif choice =="6":
                print("Exiting Customer menu.")
                break
            else:
                print("Invalid choice. Please try again.")


# waiter

def waiter_menu():
    while True:
        print("\n========== WAITER MENU ==========")
        print("1. View Orders")
        print("2. Find Order")
        print("3. Update Order")
        print("4. Cancel Order")
        print("5. Generate Bill")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice =="1":
            o.display_orders()
        elif choice =="2":
            order_id = int(input("enter order ID to find: "))
            wtr.find_order(order_id)
        elif choice =="3":
            order_id = int(input("Enter order ID to update: "))
            wtr.update_order(order_id) 
        elif choice =="4":
            order_id = int(input("Enter order ID to cancel: "))
            wtr.cancel_order(order_id)
        elif choice =="5":
            order_id = int(input("Enter order ID to generate bill: "))
            generateBill(order_id)
        elif choice =="6":
            print("Exiting waiter menu.")
            break
        else:
            print("Invalid choice. Please try again.")

#
def view_menu():
    display_menu()

#Admin module
def admin_menu():
    # Admin Login
    login_status = admin.admin_login()

    if not login_status:
        print("Login denied")
        return
    while True:
        print("\n========== ADMIN MENU ==========")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Add Category")
        print("4.  View Categories")
        print("5. View Food Menu")
        print("6. Update Food Quantity")
        print("7. Delete Food Item")
        print("8. Exit")
        choice=int(input("enter your choice (1-8)"))
        if choice == 1:
            employee_id = int(input("Enter Employee ID: "))
            name = input("Enter Employee Name: ")
            role = input("Enter Employee Role: ")
            salary = float(input("Enter Employee Salary: "))

            admin.add_employee(employee_id, name, role, salary)
        elif choice ==2:
            admin.view_employees()
        elif choice ==3:
            category=input("enter category")
            admin.add_category(category)
        elif choice ==4:
            admin.view_category()
        elif choice ==5:
            view_menu()
        elif choice ==6:
            admin.update_menu_quantity()
        elif choice ==7:
            admin.delete_menu_item()
        elif choice ==8:
            print("exiting admin")
            break
        else:
            print("Invalid choice. Please try again.")


#Manager menu

def manager_menu():
    while True:
        print("\n========== Manager MENU ==========")
        print("1. Add food item")
        print("2. Update food item")
        print("3. Delete food item")
        print("4.  View Food Menu")
        print("5. View Sales")
        print("6. Exit")
        choice=int(input("enter your choice (1-6)"))
        if choice == 1:
            manager.add_food()
        elif choice ==2:
            manager.update_quantity()
        elif choice ==3:
            manager.delete_food()
        elif choice ==4:
            manager.view_menu()
        elif choice ==5:
            manager.view_sales()
        elif choice ==6:
            print("exiting manager")
            break
        else:
            print("Invalid choice. Please try again.")

#MAIN MENU
def main_menu():
    while True:
        print("\n========== Main MENU ==========")
        print("1. ADMIN")
        print("2. MANAGER")
        print("3. WAITER")
        print("4.  CUSTOMER")
        print("5. EXIT")
        choice=int(input())
        if choice == 1:
            admin_menu()
        elif choice ==2:
            manager_menu()
        elif choice ==3:
            waiter_menu()
        elif choice ==4:
            customer_menu()
        elif choice ==5:
            print("Exiting Main menu")
            break
        else:
            print("Invalid input")
main_menu()