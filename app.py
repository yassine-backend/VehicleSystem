import json
import os
vehicles = {}

def add_veh():
            add_veh = input("Add Vehicle:").upper()
            if add_veh in vehicles:
                  print("Veh Alrady in DB if its other one pls add Modelnumber or uniquecharacter to it ")
                  return
            km = int(input("Enter KM : "))
            if km >=0:
                vehicles[add_veh] = km
                print("Done!")
            else:
                print("KM need to be equal or more then 0")

def show_veh():
    if not vehicles:
                print("Its Empty!")
    else:   
        for key in vehicles:
           item_str = str(vehicles[key])
           print("Model:",key," - ","km:",item_str)

def find_veh():
 search = input("Enter vehicle model:").upper()
 if search in vehicles:
        item_str = str(vehicles[search])
        print("Model:",search," - ","km:",item_str)
 else:
     print("Not Found!")

def del_veh():
    Del = input("Model Of Vehicle:").upper()
    if Del in vehicles:
                vehicles.pop(Del)
                print("Vehicle Deleted Successfully!")
    else:
                print("Model Not Found!")

def km_value():
     if not vehicles:
                print("Its Empty!")
     else:   
                for key in vehicles:
                   item_str = str(vehicles[key])
                   print("Model:",key," - ","km:",item_str)

                model = input("Choose veh by name to change the km value:").upper()
                if model not in  vehicles:
                      print("Veh Not Found")
                      return
                newkm = int(input("what's the new value :"))
                if newkm <0:
                      print("Invalid Value! need to be 0 or greater")
                      return
                if model in vehicles:
                    vehicles[model] = newkm
                    print("Done")
                else:
                    print("Veh not found!!")

def exit_program():
      with open("data.json", "w") as f:
        json.dump(vehicles, f)
      print("DB SAVED!! - GoodBye <3")


def save_db():
           with open("data.json", "w") as f:
             json.dump(vehicles, f)

def laod_db(filename="data.json"):

    if not os.path.exists(filename):
        with open(filename, "w") as f:
            json.dump({}, f)
        return {}

    try:
        with open(filename, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        with open(filename, "w") as f:
            json.dump({}, f)
        return {}
laod_db()
save_db()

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
            add_veh()

        elif choice == 2:
            show_veh()     

        elif choice == 3:
            find_veh()

        elif choice == 4:
            del_veh()

        elif choice == 5:
            km_value()

        elif choice == 6:
                exit_program()
                break
    except ValueError:
          print("Please enter a valid number")
