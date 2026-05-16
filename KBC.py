import math
import random
import datetime

def load_questions(filename):
    questions=[]
    with open(filename,"r",encoding="utf-8") as file:
        lines=[line.strip() for line in file if line.strip()!=""]
        for i in range (0,len(lines),7):
            if i + 6 < len(lines):
                questions.append({
                    "QUESTIONS":lines[i],
                    "OPTIONS":lines[i+1:i+5],
                    "ANSWERS": int(lines[i+5]),
                    "MONEY": int(lines[i+6])
                })
    return questions
# data=load_questions("kbc.txt")
# print(data)

def save_log(amount,duration):
    with open("kbc_price.txt","a") as file:
        file.write(f"QUIZ STARTED ON: {datetime.datetime.now()}\n")
        file.write(f"TOTAL AMOUNT WIN:{amount}\n")
        file.write(f"TOTAL DURATION:{duration}\n")

def play_kbc():
    print("WELCOME TO APANA KBC:")
    questions=load_questions("kbc.txt")

    if len(questions)==0:
        print("INVALID FILE:")

    random.shuffle(questions)
    total_amount=0
    start_time=datetime.datetime.now()
    print(f"QUIZ STARTED AT : {start_time.strftime("%d-%m-%y %H:%M:%S")}")

    max_questions=min(15,len(questions))

    for i in range(max_questions):
        q=questions[i]
    print(f"QUESTIONS:{i+1} | AMOUNT : {q["MONEY"]}")
    print(f"{q["QUESTIONS"]}")

    for idx,b in enumerate(q["OPTIONS"],1):
        print(f"{idx}.{b}")

        try:
            choice=int(input("Enter Choice in no (1-4):"))
        except ValueError:
            print("GAME OVER!!!!")
            break
        if choice==q["ANSWERS"]:
            total_amount+=q["MONEY"]
            bonus=int(math.sqrt(q["MONEY"]))
            print("CORRECT ANSWER :")
            print(f"BONUS POINT:{bonus}")
            print(f"TOTAL AMOUNT : {total_amount}")
        else:
            print("GAME OVER")
            print(f"CURRENT AMOUNT :{total_amount}")
            break

    end_time=datetime.datetime.now()
    duration=end_time-start_time
    print("GAME OVER")
    print(f"GAME ENDED AT : {end_time}")
    print(f"TOTAL DURATION :{duration}")

    save_log(total_amount,duration)

play_kbc()










