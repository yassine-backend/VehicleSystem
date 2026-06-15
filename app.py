vehicles = []


while True:
    print("1. Add a vehicle")
    print("2. View all vehicles")
    print("3. Exit") 
    choice = int(input())
    if choice == 1:
        add_veh = input("Add Vehicle:")
        vehicles.append(add_veh)
    if choice == 2:
        result = '\n'.join(vehicles)
        print("Vehicle Models:\n")
        print(result)
        input()
    if choice == 3:
        print("GoodBye <3")
        break
