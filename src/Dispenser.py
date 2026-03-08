from Fuel import Fuel


class Dispenser:
    def __init__(self):
        self.fuels: dict[str, Fuel] = {}


    def add_fuel(self,fuel_name: str, price_per_liter : float, quantity : float):
        fuel = Fuel(fuel_name, price_per_liter, quantity)
        if fuel.fuel_name in self.fuels:
            raise ValueError(f"{fuel.fuel_name} is already registered.")
        self.fuels[fuel.fuel_name] = fuel
        print(f"{fuel.fuel_name} registered on dispenser ")


    def remove_fuel(self,fuel_name: str):

        if fuel_name not in self.fuels:
            raise ValueError(f"{fuel_name} cannot be found in dispenser.")
        del self.fuels[fuel_name]
        print(f"{fuel_name} registered on dispenser ")

    def restock_fuel(self, fuel_type: str, quantity: float):
        if fuel_type not in self.fuels:
            raise KeyError(f"{fuel_type} is not available on this dispenser.")
        self.fuels[fuel_type].restock(quantity)

    def dispense_fuel(self, fuel_type: str, amount: float):
        if fuel_type not in self.fuels:
            raise ValueError(f"{fuel_type} is not available on this dispenser.")

        fuel = self.fuels[fuel_type]

        if fuel.quantity < amount:
            raise ValueError("fuel out of stock")
        fuel.quantity -= amount

        cost = amount * fuel.price_per_liter
        return cost

    def get_fuel_and_their_stock_available(self):
        for fuel in self.fuels.values():
            print(f"{fuel.fuel_name} and quantity is {fuel.quantity} \n")