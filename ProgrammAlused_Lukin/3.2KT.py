import random
from math import *
õige = 0
try: #4 · Vigade kontroll
    print("Tere! See programm kontrollib sinu matemaatikateadmisi.")
    valik=input("Vali tase (1, 2, voi 3):") #1 · Tervitus ja tase
    if valik == '1':
        N = int(input("Mitu näidet soovid lahendada?: "))
        if N > 0: 
            for i in range(N): #5 · Tsükli lõpp
                naide = f"{random.randint(1, 10)} {random.choice(['+', '-'])} {random.randint(1, 10)}" #2 · Tehted ja arvud
                vastus = float(input(f"{i + 1}. naide: {naide} = "))
                if vastus == eval(f"{naide}"): #See on funktsioon, mis arvutab näite 
                    print("õige")
                    õige += 1
                else:
                    print("Vale")
    elif valik == '2':
        N = int(input("Mitu näidet soovid lahendada?: "))
        if N > 0: 
            for i in range(N):
                naide = f"{random.randint(1, 50)} {random.choice(['+', '-', '*', '/'])} {random.randint(1, 25)}" 
                vastus = float(input(f"{i + 1}. naide: {naide} = "))
                if round(vastus, 2) == round(eval(f"{naide}"),2):  #3 · Vastuste kontroll
                    print("õige")
                    õige += 1
                else:
                    print("Vale")
    elif valik == '3':
        N = int(input("Mitu näidet soovid lahendada?: "))
        if N > 0: 
            for i in range(N):
                täht = random.choice(['+', '-', '*', '/', '**'])
                if täht == '**':
                    naide = f"{random.randint(1, 100)} {täht} {random.randint(2, 3)}" 
                else:
                    naide = f"{random.randint(1, 100)} {täht} {random.randint(1, 50)}"
                vastus = float(input(f"{i + 1}. naide: {naide} = "))
                if round(vastus, 2) == round(eval(f"{naide}"),2): 
                    print("õige")
                    õige += 1
                else:
                    print("Vale")
    else:
        print("Viga: Palun sisesta 1-3 ")
    print("*** Kokkuvõte ***")
    print(f"Õigeid vastuseid: {õige} / {N} ")
    protsent = round(õige / N * 100)
    print(f"Tulemus: {protsent}%") #6 · Tulemuse hindamine
    if 60 > protsent >=0:
        print("Hinne: 2")
    elif 75 > protsent >= 60:
        print("Hinne: 3")
    elif 90 > protsent >= 75:
        print("Hinne: 4")
    elif 100 > protsent >= 90:
        print("Hinne: 5")
except ValueError:
    print("Palun sisesta arvuline väärtus!")