
class MenuItem:
    def __init__(self, item, name, category, price, quantity):
        self.item = item
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


menu = [
    MenuItem(101, "Burger", "FastFood", 120, 6),
    MenuItem(102, "Pizza", "FastFood", 250, 6),
    MenuItem(103, "Biryani", "MainCourse", 180, 5),
    MenuItem(104, "FriedRice", "MainCourse", 140, 7),
    MenuItem(105, "IceCream", "Dessert", 80, 6),
    MenuItem(106, "Milkshake", "Dessert", 110, 6),
    MenuItem(107, "Sandwich", "FastFood", 100, 8),
    MenuItem(108, "Noodles", "MainCourse", 130, 7),
    MenuItem(109, "FrenchFries", "FastFood", 90, 10),
    MenuItem(110, "Coffee", "Beverage", 60, 10),
    MenuItem(111, "Pasta", "MainCourse", 160, 7),
    MenuItem(112, "GulabJamun", "Dessert", 60, 8)
]


def display_menu():
    print("\n========== RESTAURANT MENU ==========")
    print(f"{'ID':<10}{'Name':<15}{'Category':<15}{'Price':<10}{'Quantity':<10}")
    for item in menu:
        print(f"{item.item:<10}{item.name:<15}{item.category:<15}{item.price:<10}{item.quantity:<10}")


#display_menu()
def search_food(food_name):
    found=False
    for item in menu:
        if item.name.lower()==food_name.lower():
             print("\nFood Found!")
             print("ID:", item.item)
             print("Name:", item.name)
             print("Category:", item.category)
             print("Price:", item.price)
             print("Quantity:", item.quantity)
             found=True
             break
        else:
            print("Item is not available in the menu.")

def add_food(item, name, category, price, quantity):

    new_food = MenuItem(item, name, category, price, quantity)

    menu.append(new_food)

    print("Food added successfully!")

def Update_quantity(item, new_quantity):
    for food in menu:
        if food.item==item:
            food.quantity=new_quantity
            print("Quantity updated successfully!")
            return
    print("Food item not found in the menu.")

def delete_food(item_id):
    for item in menu:
        if item.item == item_id:
            menu.remove(item)
            print("Food deleted successfully!")
            return

    print("Food item not found!")