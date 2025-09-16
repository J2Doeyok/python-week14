class Restaurant:
    def __init__(self):
        # Menu items
        self.menu = {
            "Rice": 1500,
            "Chicken": 2500,
            "Pizza": 3000,
            "Salad": 1000
        }
        # Number of tables available
        self.total_tables = 5
        self.booked_tables = 0

    def show_menu(self):
        print("------ MENU ------")
        for item, price in self.menu.items():
            print(f"{item}: ₦{price}")
        print("------------------")

    def check_table(self):
        available_tables = self.total_tables - self.booked_tables
        if available_tables > 0:
            print(f"Table available! ({available_tables} left)")
            return True
        else:
            print("Sorry, no tables available.")
            return False

    def place_order(self, order_item):
        if order_item not in self.menu:
            print(f"{order_item} is not on the menu.")
            return

        if self.check_table():
            self.booked_tables += 1
            print(f"Order placed: {order_item} - ₦{self.menu[order_item]}")
            print(f"Table booked successfully.")
        else:
            print("Please wait for a table to be free, or come back another time")


restaurant = Restaurant()

#Show the menu
restaurant.show_menu()

#Customer order
restaurant.place_order("Pizza")
restaurant.place_order("Rice")
restaurant.place_order("Chicken")
restaurant.place_order("Salad")
restaurant.place_order("Pizza")
restaurant.place_order("Rice")   # no more tables
