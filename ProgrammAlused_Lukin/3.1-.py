# x = 0
# while x < 30:
#     if x % 2 == 1:
#         print(x, end=" ")
#     x += 1

# x = 0
# while True:
#     if x % 2 == 1:
#         print(x, end=" ")
#     if x == 30:
#         break
#     x += 1

# for i in range(1, 31, 2):
#     print(i, end=" ")

# kogus = int(input("kogus: "))
# summa = 0
# i = 1
# while i <= kogus:
#     summa = summa + i
#     i = i + 1
# print("Summa:", summa)
# print("Keskmine:", summa / kogus)

# kogus = 0
# suurim = None
# for i in range(5):
#     arv = float(input(f"{i + 1}. arv: "))
#     if arv > 0:
#         kogus += 1
#     if suurim is None or arv > suurim:
#         suurim = arv
# print("Positiivseid arve:", kogus)
# print("Suurim arv:", suurim)

# for rida in range(1, 4):
#     for veerg in range(0, 10):
#         print(veerg, end=" ")
#     print()    # rea lõpp




while True:
    print("Vali Ülesande 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15")
    valik=input("Sisesta Ülesande numberi (1-15) voi 'q' valjumiseks:")
    if valik == '1':
    #Ülesande 3.1
        i = 0 #loendur
        kogus = 0
        while i < 15:
            arv = float(input(f"{i + 1}. arv: "))
            if arv.is_integer():
                kogus += 1
            i += 1
        print("Täisarve: ", kogus)
    elif valik == '2':
#Ül 3.2
        try:
            while True:
                A = int(input("Sisesta arv A: "))
                if A > 0:
                    summa = 0
                    for i in range(1,A+1):
                        summa += i
                    print("Summa: ", summa)
                    break
                else:
                        print("Palun sisesta positiivne täisarv")
        except ValueError:
            print("palun sisesta arv")
    elif valik == '3':
    #Ül 3.3
        i = 0 #loendur
        korrutis = 1
        while i < 8:
            arv = float(input(f"{i + 1}. arv: "))
            if arv>0:
                korrutis *= arv
            i += 1
        print("Täisarve: ", korrutis)
    elif valik == '4':
        #Ül 3.4
        for i in range(10, 21):
            print(f"{i}^2 on {i**2}")
    elif valik == '5':
        #Ül 3.5
        try:
            while True:
                N = int(input("Sisestva arv N > 0: "))
                if N > 0: break
            summa = 0
            for i in range(N):
                arv = float(input(f"{i + 1}. arv: "))
                if arv<0:
                    summa += arv
            print("Täisarve: ", summa)
        except ValueError:
             print("palun sisesta arv")
    elif valik == '6':
        #3.15
        for rida in range(1, 10):
            for veerg in range(0, 10):
                print(veerg, end=" ")
            print() #iseseisev töö
    elif valik == '7':
        #Ül 3.9
        while True:
            try:
                summa=0
                S = float(input("Panka pandi: "))
                N = int(input("Kui palju aastat? :"))
                if S>0 and N>0: 
                    summa= S*(1.03)**N
                    print(f"{N} aasta pärast on summa {round(summa, 2)} eurot")
                    break
                else:
                    print("Vastus ei sobib, palun sisesta teie rahad ja aastat")
            except ValueError:
                print("palun sisesta arv")
                continue #iseseisev töö
    elif valik == '8':
        #Ül 6
        pos_kogus=0
        neg_kogus=0
        null_kogus=0
        while True:
            try:
                N= int(input("sisesta arv N > 0: "))
                if N > 0: break
            except ValueError:
                print("palun sisesta arv")
                continue
        for i in range(N):
            while True:
                try:
                    arv=float(input(f"{i + 1}. arv: "))
                    break
                except ValueError:
                    print("palun sisesta arv")
            if arv < 0:
                print("Negatiivne arv")
                neg_kogus += 1
            elif arv > 0:
                print("Positiivne arv")
                pos_kogus += 1
            else:
                print("Null")
                null_kogus += 1
        print(f"""
        Negatiivsete arvude kogus: {neg_kogus}
        Positiivsete arvude kogus: {pos_kogus}
        Nullide kogus: {null_kogus}""")
    elif valik == '9':
        #ül 7
        while True:
            try:
                A = int(input("Sisesta arv A:"))
                B = int(input("Sisesta arv B:"))
                K = int(input("Sisesta arv K:"))
                break
            except ValueError:
                print("palun sisesta arv")
            if A>B:
                print(A=B, B=A)
                A,B=B,A
            elif K==0:
                print("0 ei sobib")
        print(f"Arvud vahemikus [{A}, {B}] mis on {K}-ga jaguvad:")
        for i in range (A, B + 1):
            if 1 % K == 0:
                print(i)
    elif valik == '10':
     #3.21
        kokku=""
        for i in range(10):
            try:
                arv=int(input(f"{i + 1}. arv: "))
                if arv<0:
                    arv=arv*-1
                kokku+=f"{arv}, "
            except ValueError:
                print("palun sisesta arv")
        print("arvud olid", kokku) #iseseisev töö
    elif valik == '11':
        #Ül 3.24
        summa=0
        while True:
            try:
                N= int(input("sisesta kui palju õpilased on: "))
                if N > 0: break
            except ValueError:
                print("palun sisesta arv N>0")
                continue
        for i in range(N):
            while True:
                try:
                    arv=float(input(f"{i + 1}. õpilane pikkus  on: "))
                    if arv<55 or arv>250:
                        print("pikkus ei sobib")
                    else:
                        print("pikkus sobib")
                        break
                except ValueError:
                    print("palun sisesta arv")
            summa+=arv
        keskmine = summa/N
        print("keskmine pikkus on: ", keskmine) #iseseisev töö
    elif valik == '12':
        #Ül 3.18
        for arv in range(20,51,1):
            if arv % 5 != 0:
                if arv % 3 == 0:
                    print(arv) #iseseisev töö
    elif valik.lower() == 'q':
        break
    else:
        print("Viga: Palun sisesta 1-5 või q")
             