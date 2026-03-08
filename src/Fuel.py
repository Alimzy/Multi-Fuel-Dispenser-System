class Fuel:
    def __init__(self,fuel_name: str,price_per_liter: float,quantity: float):
        self.__fuel_name = fuel_name
        self.__price_per_liter = price_per_liter
        self.__quantity = quantity
    @property
    def fuel_name(self):
        return self.__fuel_name

    @fuel_name.setter
    def fuel_name(self,new_fuel_name):
        self.__fuel_name = new_fuel_name

    @property
    def price_per_liter(self):
        return self.__price_per_liter

    @price_per_liter.setter
    def price_per_liter(self,new_price_per_liter):
        if new_price_per_liter <= 0:
            raise ValueError("Price must be greater than zero.")
        self.__price_per_liter = new_price_per_liter

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self,new_quantity):
        self.__quantity = new_quantity

    def restock(self, amount: float):
        if amount <= 0:
            raise ValueError("Restock amount must be positive.")
        self.__quantity += amount



