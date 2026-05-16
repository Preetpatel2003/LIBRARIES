import math
import random
import datetime

file = "Water_wastage.txt"
normal_usage = 300

def get_today():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def simulation_usage():
    return random.randint(100, 500)

def calculate_wastage(liters):
    wastage = max(0, liters - normal_usage)
    risk_score = math.sqrt(wastage)

    if wastage == 0:
        print("NO WASTAGE")
    elif risk_score > 10:
        print("HIGH WASTAGE")
    elif risk_score >0 and risk_score >10:
        print("Low Wastage")
    else:
        print("No Wastage")

    return wastage, risk_score

def save_record(date, used, allowed, wastage):
    with open(file, "a") as f:
        f.write(
            f"DATE     : {date}\n"
            f"USAGE    : {used}\n"
            f"ALLOWED  : {allowed}\n"
            f"WASTAGE  : {wastage}\n"
            f"--------------------------\n"
        )

def show_history():
    try:
        with open(file, "r") as f1:
            print("\nWater Wastage History\n")
            print(f1.read())
    except FileNotFoundError:
        print("No Records Found")

def main():
    today = get_today()
    used = int(input("Enter water usage (liters): "))
    wastage, risk_score = calculate_wastage(used)
    print("\nWater Usage Report")
    print("Date    :", today)
    print("Used    :", used)
    print("Status  :", risk_score)

    save_record(today, used, normal_usage, wastage)
show_history()
main()
