import json
import os
vehicles = {}

def add_veh():
            add_veh = input("Add Vehicle:").upper()
            if add_veh in vehicles:
                  print("Veh Alrady in DB if its other one pls add Modelnumber or uniquecharacter to it ")
                  return
            km = int(input("Enter KM : "))
            year = int(input("What year is the car: "))
            color = str(input("Color of the car : ")).upper()
            if year <0 or year >9999:
                  print("Please put Valid Year")
                  return
            if km >=0:
                vehicles[add_veh] = dict(year_value=year, color=color, km_v=km)
                print("Done!")
            else:
                print("KM need to be equal or more then 0")

def show_veh():
    if not vehicles:
         print("Its Empty")
         return
    for i in vehicles:
         print("Model:",i , "Year:", vehicles[i]["year_value"], "Color:", vehicles[i]["color"], "km:", vehicles[i]["km_v"])

def find_veh():
 search = input("Enter vehicle model:").upper()
 if search in vehicles:
         print("Model:",search , "Year:", vehicles[search]["year_value"], "Color:", vehicles[search]["color"], "km:", vehicles[search]["km_v"])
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
                    print("Model:",key , "Year:", vehicles[key]["year_value"], "Color:", vehicles[key]["color"], "km:", vehicles[key]["km_v"])

                model = input("Choose veh by name to change the km value:").upper()
                if model not in  vehicles:
                      print("Veh Not Found")
                      return
                newkm = int(input("what's the new value :"))
                if newkm <0:
                      print("Invalid Value! need to be 0 or greater")
                      return
               
                vehicles[model]["km_v"] = newkm
                print("Done")
              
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

vehicles = laod_db()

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
            save_db()
        elif choice == 2:
            show_veh()     

        elif choice == 3:
            find_veh()

        elif choice == 4:
            del_veh()
            save_db()
        elif choice == 5:
            km_value()
            save_db()
        elif choice == 6:
                exit_program()
                break
    except ValueError:
          print("Please enter a valid number")
