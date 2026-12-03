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

hinded=[]
for i in range(randint(1, 5), randint(5, 50)):
    hinne=randint(1,5)
    hinded.append(hinne)
print("Hinded: ", hinded)
print("Hindete arv: ", len(hinded))
keskmine=round(sum(hinded)/len(hinded),2)
print("Keskmine hinne: ", keskmine)
print("parim hinne: ", max (hinded))
print("halvim hinne: ", min(hinded))
print("viiteid on: ", hinded.count(5))
    