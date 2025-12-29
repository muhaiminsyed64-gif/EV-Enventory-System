# ==========================================================
# Project: EV Inventory Management System
# Developer: Syed Muhaiminul Islam
# Technology: Python (Object-Oriented Programming)
# ==========================================================

class Boat:
    """Base class representing a general boat"""
    def __init__(self, model, year, length, price, condition):
        self.model = model
        self.year = year
        self.length = length
        self.price = price
        self.condition = condition

    def display_info(self):
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")
        print(f"Length: {self.length} ft")
        print(f"Price: ${self.price}")
        print(f"Condition: {self.condition}")


class PowerBoat(Boat):
    """Child class for engine-powered boats (Inheritance)"""
    def __init__(self, model, year, length, price, condition, engine_type):
        super().__init__(model, year, length, price, condition)
        self.engine_type = engine_type

    def display_info(self):
        super().display_info()
        print(f"Engine Type: {self.engine_type}")


class Inventory:
    """Class to manage the collection of boats"""
    def __init__(self):
        self.boats = []

    def add_boat(self, boat):
        self.boats.append(boat)

    def display_inventory(self):
        if not self.boats:
            print("Inventory is currently empty.")
            return
        
        print("\n--- Available Boat Inventory ---")
        for index, boat in enumerate(self.boats):
            print(f"{index + 1}. {boat.model} ({boat.year})")

    def show_details(self, index):
        if 0 <= index < len(self.boats):
            print("\n--- Detailed Information ---")
            self.boats[index].display_info()
        else:
            print("Invalid selection! Please enter a correct index.")


def main():
    # Initialize the Inventory
    my_inventory = Inventory()

    # Adding sample data (boats) to the inventory
    b1 = PowerBoat("SeaRay 230 SPX", 2023, 23, 85000, "New", "MerCruiser 4.5L")
    b2 = PowerBoat("SeaRay SLX 250", 2022, 25, 115000, "New", "MerCruiser 6.2L")
    b3 = PowerBoat("SeaRay 280 Sundeck", 2021, 28, 130000, "Used", "MerCruiser 6.2L MPI")

    my_inventory.add_boat(b1)
    my_inventory.add_boat(b2)
    my_inventory.add_boat(b3)

    # Displaying the list of boats
    my_inventory.display_inventory()
    
    # Example: Display details of the first boat
    my_inventory.show_details(0)

if __name__ == "__main__":
    main()