from Dispenser import Dispenser


class FuelAttendant:
    id_count = 1

    def __init__(self, name: str ):
        self.name = name
        self.employee_id = None
        self.generate_id()
        self.dispenser = Dispenser()
        self.transaction_history = []

    def generate_id(self):
        self.employee_id = FuelAttendant.id_count
        FuelAttendant.id_count +=1



    def add_fuel(self, fuel_name: str, price_per_liter: float,quantity: float):
        self.dispenser.add_fuel(fuel_name, price_per_liter, quantity)

    def remove_fuel(self, fuel_name: str):
        self.dispenser.remove_fuel(fuel_name)

    def restock_fuel(self, fuel_type: str, quantity: float):
        self.dispenser.restock_fuel(fuel_type, quantity)

    def display_available_fuels(self):
        self.dispenser.get_fuel_and_their_stock_available()

    def serve_customer(self, fuel_type: str, amount: float):


        cost = self.dispenser.dispense_fuel(fuel_type, amount)

        receipt = {
            "attendant":  self.name,
            "fuel_type":  fuel_type,
            "litres":     amount,
            "total_cost": cost
        }

        self.transaction_history.append(receipt)
        self.print_receipt(receipt)


    def print_receipt(self, receipt: dict):
        print("------- RECEIPT -------")
        print(f"Attendant : {receipt['attendant']}")
        print(f"Fuel      : {receipt['fuel_type']}")
        print(f"Litres    : {receipt['litres']}L")
        print(f"Total     : ₦{receipt['total_cost']}")
        print("-----------------------")


    def print_transaction_history(self):
        for receipt in self.transaction_history:
            self.print_receipt(receipt)

