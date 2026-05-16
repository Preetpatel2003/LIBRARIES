import math
import random
import datetime

file="parking_bill.txt"
rate_per_hour=50

def generate_entry_time():
    return datetime.datetime.now()

def parking_duration():
    return random.randint(60,360)

def calculate_charge(minutes):
    billable_hours=math.ceil(minutes/60)
    billable_amount=max(1,math.floor(billable_hours))
    return billable_amount,billable_amount*rate_per_hour

#vechile no , entry time , exit time , duration , charge
def save_to_file(vehicle_no,entry_time,exit_time,duration,charge):
    with open(file,"a") as f:
        f.write(f"VEHICLE NO: {vehicle_no}\n"
                f"ENTRY TIME: {entry_time}\n"
                f"EXIT TIME: {exit_time}\n"
                f"DURATION: {duration}\n"
                f"CHARGE: {charge}\n"
                f"---------------------------------\n")
        return vehicle_no,entry_time,exit_time,duration,charge

def read_log():
    print("Parking data\n")
    try:
        with open(file,"r")as f1:
            print(f1.read())
    except FileNotFoundError:
        print("File Not Found")

def main():
        vehicle_no=f"GJ{random.randint(1,30)}{random.randint(1111,9999)}"
        entry_time=generate_entry_time()
        duration=parking_duration()
        exit_time=entry_time+datetime.timedelta(minutes=duration)
        hours,charge=calculate_charge(duration)

        save_to_file(vehicle_no, entry_time, exit_time, duration, charge)
        read_log()
main()



