#password=1234567890
#username=Admin

import menu
employee_list = []

category_list = ["FastFood", "MainCourse", "Dessert", "Beverage"]
class Employee:
    def __init__(self,employee_id,name,role,salary):
        self.employee_id=employee_id
        self.name=name
        self.role=role
        self.salary=salary
    def display_employee(self):
        print("Employee ID:",self.employee_id)
        print("Employee Name:",self.name)
        print("Employee Role:",self.role)
        print("Employee Salary:",self.salary)
def add_employee(employee_id,name,role,salary):
    new_employee=Employee(employee_id,name,role,salary)
    employee_list.append(new_employee)
    print("Employee added successfully!")
def view_employees():
    if(len(employee_list)==0):
        print("No employee found!")
    else:
        print("\n========== EMPLOYEE DETAILS ==========")
        for i in range(len(employee_list)):
            print("Employee",i+1)
            employee_list[i].display_employee()
def add_category(category):
    for c in category_list:
        if c.lower() == category.lower():
            print("Category already exists!")
            return
    category_list.append(category)
    print("Category added successfully!")

def view_category():
    if(len(category_list)==0):
        print("No category found!")
    else:
        print("\n========== CATEGORY DETAILS ==========")
        for i in range(len(category_list)):
            print("Category",i+1)
            print("Category Name:", category_list[i])
def update_menu_quantity():
    food_id=int(input("Enter food ID to update quantity: "))
    new_quantity=int(input("enter new quantity:"))
    found=False
    for item in menu.menu:
        if item.item==food_id:
            found=True
            break
    if (found is True and new_quantity>=0):
        menu.Update_quantity(food_id,new_quantity)
    elif not found:
        print("Not found")
    else:
        print("Invalid quantity")

def delete_menu_item():
    food_id=int(input("Enter food ID to delete: "))
    found=False
    for item in menu.menu:
        if item.item==food_id:
            found=True
            break
    if found:
        menu.delete_food(food_id)
    else:
        print("Food item not found!")
def admin_login():
    pas="1234567890"
    user="Admin"
    user_name=input("enter username:")
    password=(input("enter password: "))
    if(user_name==user and password==pas):
        print("login succesfull")
        return True
    else:
        print("Login failed")
        return False
