vehicles = []


while True:
    print("\n=== Vehicle System ===")
    print("1. Add a vehicle")
    print("2. View all vehicles")
    print("3. Search Vehicle") 
    print("4. Delete Vehicle")
    print("5. Quit")
    try:
        choice = int(input())
        if choice == 1:
            add_veh = input("Add Vehicle:").upper()
            vehicles.append(add_veh)

        elif choice == 2:
            result = '\n'.join(vehicles)
            if not vehicles:
                print("Its Empty!")
            else:   
                print("Vehicle Models:\n")
                
                print(result)
                
                input()
        elif choice == 3:
            search = input("Enter vehicle model:").upper()
            if search in vehicles:
                print("Found It! : ",search)
            else:
                print("Not Found!")
        

        elif choice == 4:
            Del = input("Model Of Vehicle:").upper()
            if Del in vehicles:
                vehicles.remove(Del)
                print("Vehicle Deleted Successfully!")
            else:
                print("Model Not Found!")
        elif choice == 5:
            print("GoodBye <3")
            break
        else:
            print("Invalid Option!")
    except ValueError:
        print("Invalid Input Please Use Only Numbers")