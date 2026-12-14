# import Minu_Oma_Module 
from Minu_Oma_Module import *


# tervita("Kasutaja")
# nimi1 = input("Sisesta oma nimi: ")
# tervita(nimi1)

# tulemus=summa(5, 10)
# print(f"Kahe arvu summa on: {tulemus}")
# a = int(input("Sisesta esimene arv: "))
# b = int(input("Sisesta teine arv: "))
# tulemus=summa(a, b)
# print(f"Kahe arvu summa on: {tulemus}")

# a = float(input("Sisesta esimene arv: "))
# b = float(input("Sisesta teine arv: "))
# tulemus_s, tulemus_k = summa_ja_korrutis(a, b)
# print(f"Kahe arvu summa on: {tulemus_s}")
# print(f"Kahe arvu korrutis on: {tulemus_k}")

# hind_kaibemaksuga = arvuta_käibemaks()
# print(f"Hind käibemaksuga on: {hind_kaibemaksuga}")

# hind = float(input("Sisesta hind: "))
# hind_k_l = arvuta_käibemaks_lambda(hind)
# print(f"Hind käibemaksuga (lambda) on: {hind_k_l}")

# opilased = [("Mari", 17), ("Juku", 15), ("Anu", 16)]
# print(sorted(opilased, key=lambda o: o[1]))     # vanuse järgi
# print(max(opilased, key=lambda o: o[1]))        # vanim

# arv = int(input("sisesta arv faktoriali leidmiseks: "))
# arv_f = faktorial(arv)
# print(f"teie arv faktorial on: {arv_f}")


while True:
    print("Vali Ülesande 1,2,3,4,5") #endale ülesande valimine
    valik=input("Sisesta Ülesande numberi (1-5) voi '0' valjumiseks:")
    if valik == '1':
        #2. Ruut
        print(" ")
        ümbermõõdu, pindal, diagonaal = square()
        print(f"See ruut ümbermõõdu on: {ümbermõõdu}")
        print(f"See ruut pindal on: {pindal}")
        print(f"See ruut diagonaal on: {round(diagonaal,2)}")
    if valik == '2':
        #3. Aastaajad
        print(" ")
        kuu = int(input("Sisesta kuu: "))
        hooaeg = season(kuu)
        print(hooaeg)
    if valik == '3':
        #11. Pangahoius
        print(" ")
        raha = float(input("Kui palju raha soovite panka panna?: "))
        aastat = int(input("Kui pikaks ajaks te raha deponeerite?: "))
        vastus = bank(raha, aastat)
        print (vastus)
    if valik == '4':
        #7. Ring
        print(" ")
        raadius = float(input("Sisesta ringi raadiuse: "))
        ümbermõõdu, pindala = circle(raadius)
        print(f"ringi ümbermõõdu on {round(ümbermõõdu, 2)}")
        print(f"ringi pindala on {round(pindala, 2)}") 
    if valik == '5':
        #7. Tervitus
        print(" ")
        nimi = str(input("Sisesta oma nimi: "))
        keel = str(input("Valige keel (et/en/ru): "))
        tervitus = greet(nimi, keel)
        print(tervitus)
    elif valik.lower() == '0': #0=quit
        break
    else:
        print("Viga: Palun sisesta 1-5 või q")