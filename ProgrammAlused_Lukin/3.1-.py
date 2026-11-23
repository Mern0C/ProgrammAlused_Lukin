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
    print("Vali Ülesande 1,2,3,4,5,6,7,8,9,10")
    valik=input("Sisesta Ülesande numberi (1-10) voi 'q' valjumiseks:")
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
    elif valik == '6': #!!!!!!!!!!!
        #3.15
        for rida in range(1, 10):
            for veerg in range(0, 10):
                print(veerg, end=" ")
            print() 
    elif valik == '7':
        #Ül 3.9
        summa=0
        S = float(input("Panka pandi: "))
        N = int(input("Kui palju aastat? :"))
        if S>0 and N>0:
            summa= !!!!!!!

    elif valik.lower() == 'q':
        break
    else:
        print("Viga: Palun sisesta 1-5 või q")
             