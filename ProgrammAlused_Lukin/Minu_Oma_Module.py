from math import *

def tervita(nimi: str):
    """
    Funktsioon tervitab kasutajat nime järgi
    nimi str - kasutaja nimi
    """
    print(f"Tere, {nimi}")

def summa (a: int, b: int) -> int:
    """
    Funktsioon tagastab kahe arvu summa.
    a: int - esimene arv
    b: int - teine arv
    return: int - kahe arvu summa
    """
    return a + b


def summa_ja_korrutis(a: float, b: float) -> tuple:
    """
    Funktsioon tagastab kahe arvu summa ja korrutise.
    a: float - esimene arv
    b: float - teine arv
    return: tuple - kahe arvu summa ja korrutis
    """
    summa = a + b
    korrutis = a * b
    return summa, korrutis

KÄIBEMAKS=0.24
def arvuta_käibemaks() -> float:
    """
    Funktsioon tagastab hind käibemaksuga.
    return: float - hind käibemaksuga
    """
    hind = float(input("Sisesta hind: "))
    hind_kaibemaksuga = hind * (1+KÄIBEMAKS)
    return hind_kaibemaksuga

#anonüümsed funktsioonid
arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

def faktorial(n: int) ->int:
    """
    Funktsioon tagastab arvu n fantoriaali
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n < 0:
        raise ValueError("Faktoriaal on defeneeritud ainult mittengetiivsete arvude jaoks")
    tulemus = 1
    for i in range (2, n + 1):
        tulemus *= i
    return tulemus

def faktorial_rekurssioon(n: int) -> int:
    """
    Funktsioon tagastab arvu n fantoriaali
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n == 0:
        return 1
    return n * faktorial_rekurssioon(n-1)

def square() -> float:
    """
    funktsioon square, mis võtab ühe argumendi – ruudu külje pikkuse.
    Funktsioon tagastab kolm väärtust: ruudu ümbermõõdu, pindala ja diagonaali.
    """
    külje = float(input("Sisesta ruudu külje pikkuse: "))
    ümbermõõdu = külje**2
    pindal = külje**2
    diagonaal = külje * sqrt(2)
    return ümbermõõdu, pindal, diagonaal

def season(n: int) -> str:
    """
    funktsioon season
    võtab ühe argumendi – kuu numbri (1 kuni 12).
    Funktsioon tagastab aastaaja: talv, kevad, suvi või sügis.
    """
    if n == 12 or n == 1 or  n == 2:
        p = "Hooaeg - talv"
    elif n == 3 or n == 4 or n == 5:
        p = "Hooaeg - kevad"
    elif n == 6 or n == 7 or n == 8:
        p ="Hooaeg - suvi "
    elif n == 9 or n == 10 or n == 11:
        p="Hooaeg - sügis"
    else:
        p="See vastus ei sobib"
    return p

def bank(a, years) -> float:
    """
    funktsioon bank
    võtab argumendid a ja years ja tagastab lõppsumma 10%-ga.
    """
    for i in range(years):
        a *= 1.10
    return a

def circle(r: float) -> float:
    """
    funktsioon circle
    võtab ühe argumendi – ringi raadiuse – ja tagastab kaks väärtust: ringi ümbermõõdu ja pindala
    """
    ümbermõõdu = 2 * pi * r
    pindala = pi * r**2
    return ümbermõõdu, pindala


def greet(nimi: str, keel: str = "et") -> str:
    """
    funktsioon greet
    võtab 2 argumenti: nime ja keele. 
    Keelel on vaikeväärtus "et" 
    kirjutab tervitus
    """
    if keel == "et":
        k = f"Tere, {nimi}!"
    elif keel == "en":
        k = f"Hello, {nimi}!"
    elif keel == "ru":
        k = f"Привет, {nimi}!"
    else:
        k = "See ei sobib, aga keelel vaikeväärtus on et"
    return k