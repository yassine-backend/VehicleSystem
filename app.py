vehicles = {}


while True:
    print("\n=== Vehicle System ===")
    print("1. Add a vehicle")
    print("2. View all vehicles")
    print("3. Search Vehicle") 
    print("4. Delete Vehicle")
    print("5. Change KM")
    print("6. Quit")
    try:
        choice = int(input())
        if choice == 1:
            add_veh = input("Add Vehicle:").upper()
            km = int(input("Enter KM : "))
            if km >=0:
                vehicles[add_veh] = km
            else:
                print("KM need to be equal or more then 0")

        elif choice == 2:
            if not vehicles:
                print("Its Empty!")
            else:   
                for key in vehicles:
                   item_str = str(vehicles[key])
                   print("Model:",key," - ","km:",item_str)
                

        elif choice == 3:
            search = input("Enter vehicle model:").upper()
            if search in vehicles:
                   item_str = str(vehicles[search])
                   print("Model:",search," - ","km:",item_str)
            else:
                print("Not Found!")
        

        elif choice == 4:
            Del = input("Model Of Vehicle:").upper()
            if Del in vehicles:
                vehicles.pop(Del)
                print("Vehicle Deleted Successfully!")
            else:
                print("Model Not Found!")

        elif choice == 5:
             if not vehicles:
                print("Its Empty!")
             else:   
                for key in vehicles:
                   item_str = str(vehicles[key])
                   print("Model:",key," - ","km:",item_str)

                model = input("Choose veh by name to change the km value:").upper()
                newkm = int(input("what's the new value :"))
                if model in vehicles:
                    vehicles[model] = newkm
                    print("Done")
                else:
                    print("Veh not found!!")

        elif choice == 6:
            print("GoodBye <3")
            break
        else:
            print("Invalid Option!")
    except ValueError:
        print("Invalid Input Please Use Only Numbers")