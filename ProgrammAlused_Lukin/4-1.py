from random import *
# tooted=['piim', 'leib', 'või']
# print("Tooted enne muutmist: ", tooted)
# tooted.append('juust')
# print("Tooted pärast juustu lisamist: ", tooted)
# tooted.insert(0, 'munad')
# print("Tooted pärast munad lisamist: ", tooted)
# tooted.remove('või')
# print("Tooted pärast või emaldamist: ", tooted)
# tooted.sort()
# print("Tooted pärast sorteerimist: ", tooted)
# for i, toode in enumerate(tooted, 1):
#     print(f"{i}. {toode}")
# print("tooted kokku: ", len(tooted))

# print(" ")
# hinnad=[]
# for toode in tooted:
#     hind= round(uniform(0.5,3), 2)
#     hinnad.append(hind)
# print("tooted ja hinnad")
# for i in range(len(tooted)):
#     print(f"{tooted[i]}: {hinnad[i]}€")

# arve=[]
# kokku=0
# for ost in tooted:
#     while True:
#         vastus=input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()
#         if vastus in ['jah', 'ei']:
#             break
#         else:
#             print("Palun sisesta jah või ei")
#     if vastus == 'jah':
#         while True:
#             kogus = input(f"Kui palju {ost} soovid osta? ")
#             if kogus.isdigit() and int(kogus) > 0:
#                 kogus = int(kogus)
#                 break
#             else:
#                 print("palun sisesta positiivne täisarv")
#         summa= kogus * hinnad[tooted.index(ost)]
#         kokku += summa
#         print(f"Ostetud: {kogus} x {ost} = {summa:.2f}€")
#         arve.append((ost, kogus, hind, hinnad[tooted.index(ost)], summa))
# if kokku==0:
#     print("Sa ei ostnud midagi")
# else:
#     print(f"\nArve nr{randint(1000, 9999)}")
#     for ost, kogus, hind, summa in arve:
#         print(f"{ost}: {kogus} x {hind:.2f}€ = {summa:.2f}€")
#     print(f"Kokku: {kokku:.2f}€")

# hinded=[]
# for i in range(randint(1, 5), randint(5, 50)):
#     hinne=randint(1,5)
#     hinded.append(hinne)
# print("Hinded: ", hinded)
# print("Hindete arv: ", len(hinded))
# keskmine=round(sum(hinded)/len(hinded),2)
# print("Keskmine hinne: ", keskmine)
# print("parim hinne: ", max (hinded))
# print("halvim hinne: ", min(hinded))
# print("viiteid on: ", hinded.count(5))

while True:
    print("Vali Ülesande 1,2,3,4,5") #endale ülesande valimine
    valik=input("Sisesta Ülesande numberi (1-5) voi 'q' valjumiseks:")
    if valik == '1':
        print(" ")
        vastus= ['Jah, kindlasti!', 'Jah!', 'Võib-olla!', 'Ei!']
        print("Vastan igale küsimusele, millele saab vastata jaatavalt või eitavalt!")
        küsimus = input(str("Kirjuta teie küsimus: "))
        print(f"Teie vastus on: {choice(vastus)}")  #valib juhusliku valiku
        print("kirjuta teie küsimus palun")#16. Jah/Ei vastus 
    if valik == '2':
        print(" ")
        vanused=[]
        for i in range(randint(2, 15)): #kui palju numbrit
            vanus=randint(1,100) #milline numbrit, random
            vanused.append(vanus)
        print(vanused)
        print(f"Kõige suurem arv: {max(vanused)}")
        print(f"Kõige väikseim  arv: {min(vanused)}")
        print(f"kogusumma  on: {sum(vanused)}") 
        print(f"keskmine arv on: {round(sum(vanused) / len(vanused),2)} ")#2.3. Vanused
    if valik == '3':
        print(" ")
        nimed = ['Dmitri', 'Gleb','Mihail', 'Oleg', 'Dmitri', 'Ilya', 'Mihail']
        unikaalsed = []
        for s in nimed:
            if s not in unikaalsed: #kordusteta
                unikaalsed.append(s)
        print(f"nimed ilma kordusteta: {unikaalsed}")#2.2. Kordustega nimed 
    if valik == '4':
        print(" ")
        Arvud=[]
        for i in range(randint(2, 10)): #kui palju
            arv=randint(1,100) #random numbrit
            Arvud.append(arv)
        print("Arvud:", Arvud)
        print(f"Kõige suurem arv: {max(Arvud)}")
        jagamine = max(Arvud) / len(Arvud)
        print("jagades suurima arvu loendi pikkusega: ", round(jagamine,2))
        k = Arvud.index(max(Arvud))
        Arvud.pop(k)
        Arvud.insert(k, round(jagamine,2)) #maksimaalse arvu asendamine uue arvuga
        print("Uued arvud: ", Arvud)#6. „Arvud“ 
    if valik == '5':
        print(" ")
        nimed=[]
        for i in range(5):
            nimi=(input(str(f"{i + 1}. sisesta nimi: ")))
            if nimi.isalpha():
                nimed.append(nimi)
        viimane_nimi = nimed[-1]
        nimed.sort() #A-Z
        print("Nimed: ", nimed)
        print( "viimasena lisatud nimi: ", viimane_nimi)
        while True: #kui võmalus ei sobib
            võmalus=input("Kas soovid mõnda nime muuta? (jah/ei): ").strip().lower() #eemaldab tühikud ja teeb kõik väiketähed
            if võmalus == 'jah':
                print("Eemaldame indeksi järgsi")
                nr=int(input("sisesta indeksi number(1-5): "))
                if 1<=nr <=len(nimed):
                    nimed.pop(nr-1)
                    print("Nimekiri pärast eemaldamist: ", nimed)
                    while True: #kui nimi ei sobib
                        uus_nimi=input("Sisesta uus nimi: ")
                        if uus_nimi.isalpha():
                            nimed.insert(nr-1, uus_nimi) #nimevahetus
                            print("Nimekiri pärast lisamist: ", nimed)
                            break
                        else:
                            print("Uus nimi peab sisaldama ainult tähti")
                else:
                    ("Vale indeks")
                break
            elif 'ei':
                print("nimekiri jäi muutmata ")
                break
            else:
                print("Kirjuta jah või ei")#2.1. Nimed  + Lisaülesanne
    elif valik.lower() == 'q': #q=quit
        break
    else:
        print("Viga: Palun sisesta 1-5 või q")
 