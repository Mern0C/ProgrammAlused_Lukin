#Variant hindele 3 · Arvu numbrid
print("*** Arvu numbrid ***") #' -> "
print(" ")#lisasin ""
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) # lisasin )
        break
    except ValueError: # lisasin :
        print("See ei ole täisarv")
if arv == 0: #lisasin =
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 #kustutasin ära =
    b = arv
    suurim = 0 #lisasin  suurim 
    while b > 0:
        number = b % 10
        summa += number #=+ -> +=
        kogus += 1
        b = b // 10 #lisasin tab
        if number >suurim: #lisasin
            suurim=number #lisasin
    print(f"Arvus on {kogus} numbrit") #lisasin f ja {}
    print("Numbrite summa:", summa)
    print("Suurim number: ", suurim) #lisasin


#Variant hindele 4 · Arvu uurimine
print("*** Arvu uurimine ***")
print()
while True: # lisasin :
    try:
        arv = abs(int(input("Sisesta täisarv => "))) # lisasin )
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0: #kutsusin ""
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 #kustutasin ära =
    tagurpidi = 0
    while b > 0:
        number = b % 10 # / -> %
        summa += number #=+ -> +=
        if number > suurim: #< -> >
            suurim = number
        tagurpidi = tagurpidi * 10 + number
        b = b // 10
    print("Numbrite summa:", int(summa)) # lisasin , ja int()
    print("Suurim number:", int(suurim)) #lisasin int()
    if summa % 3==0: #lisasin 
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagub 3-ga")
    print(" ") #lisasin ""
    #kustutatud ära read
    print("Tagurpidi arv:", int(tagurpidi)) #lisasin int()
    if tagurpidi == arv: # lisasin =
        print("Arv on palindroom") #' -> "
    else: # lisasin :
        print("Arv ei ole palindroom")


#Variant hindele 5 · Arvude mäng ja Syracuse’i hüpotees
print("*** Arvude mäng ***")
print("") #lisasin " "
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = abs(int(input("Sisesta täisarv => "))) #kutsusin ( ja lisasin )
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c=b=a #kutsusin = ja =
    paaris =0 #kutsusin =
    paaritu = 0 #kutsusin =
    while b > 0: #; -> :
        if b % 2 == 0: #lisasin =
            paaris += 1 #=+ -> +=
        else:
            paaritu += 1 #=+ -> +=
        b = b // 10 #kutsusin "space" ja tab
    print("Paaris:", paaris) #lisasin ,
    print("Paaritu:", paaritu) #lisasin ,
    print(" ") #lisasin " "
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0: #lisasin :
        number = a % 10
        a = a // 10
        b = b * 10
        b += number #kutsusin "space" #=+ -> +=
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi") #kutsusin (
    print()
    loendur = 0
    suurim1 = 0
    if c % 2 == 0: #lisasin =
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
        loendur += 1
        if c > suurim1:
            suurim1 = c
        if c % 2 == 0: #lisasin =
            c = c / 2 #tab
        else:
            c = (3*c + 1) / 2 #tab
        print(int(c), end=" ") #lisasin "
    print()
    print("Teoreem on tõestatud") # '' -> "
    print("Samme: ", loendur)
    print("Suurim arv jadas: ", int(suurim1))
    