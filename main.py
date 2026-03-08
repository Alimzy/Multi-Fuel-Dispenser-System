from Dispenser import Dispenser
from FuelAttendant import FuelAttendant

dispenser_one = Dispenser()
attendant = None

while True:
    menu = """
    1. Register Attendant
    2. Add Fuel
    3. Remove Fuel
    4. Sell Fuel
    5. Restock Fuel
    6. Check Available Fuel
    7. view transaction history
    8. Exit
    
    """

    print(menu)

    menu_choice = int(input("Enter your choice: "))

    match menu_choice:
        case 1:
            name = input("Enter your name: ").lower()
            attendant = FuelAttendant(name)

        case 2:
            fuel_name = input("Enter your fuel name: ").lower()
            fuel_price = float(input("Enter your fuel price: "))
            fuel_quantity = float(input("Enter your fuel quantity: "))

            attendant.add_fuel(fuel_name, fuel_price, fuel_quantity)

        case 3:
            fuel_name = input("Enter your fuel name: ").lower()
            attendant.remove_fuel(fuel_name)

        case 4:
            fuel_name = input("Enter your fuel name: ").lower()
            amount = float(input("Enter your fuel amount: "))
            attendant.serve_customer(fuel_name, amount)

        case 5:
            fuel_name = input("Enter your fuel name: ").lower()
            amount = float(input("Enter your fuel amount: "))
            attendant.restock_fuel(fuel_name, amount)

        case 6:
            attendant.display_available_fuels()

        case 7:
           attendant.print_transaction_history()

        case 8:
            break

        case _ :
            print("Invalid Choice")


