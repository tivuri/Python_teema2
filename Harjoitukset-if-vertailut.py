# H1

# Lue käyttäjältä kokonaislukuarvo. Tutki sen jälkeen oliko luku pienempi kuin 20. Jos oli, niin tulosta "Luku oli aika pieni"

# luku = int(input("Anna luku: "))

# if(luku < 20):
#     print("Luku oli aika pieni!")

# H2

# Lue käyttäjältä kokonaisluku. Jos luku oli parillinen, niin tulosta "parillinen", muuten tulosta "pariton"

# luku = int(input("Anna luku: "))

# if(luku % 2 == 0):
#     print("Luku on parillinen!")
# else:
#     print("luku on pariton!")

# H3

# Lue käyttäjältä arvosana väliltä 4-10. Jos käyttäjä syötti arvosanan oikein, esim. 5, niin tulosta

# "Arvosana oli 5"

# Muussa tapauksessa tulosta, että 

# "Arvosanan tuli olla väliltä 4-10"

# arvosana = int(input("Anna arvosana 4 ja 10 väliltä: "))

# if(arvosana <= 10 and arvosana >= 4):
#     print(f"Arvosana oli {arvosana}")
# else:
#     print("Arvosanan tuli olla väliltä 4-10")

# H4

# Kysy käyttäjältä onko ohjelmointi kivaa. Jos käyttäjä vastasi "KYLLÄ" tai "kyllä" niin tulosta

# "hyvä juttu"

# Muuten tulosta

# "Ei niin hyvä juttu"

# kysymys = input("Onko ohjelmointi kivaa? ")

# if(kysymys == "KYLLÄ" or kysymys == "kyllä"):
#     print("hyvä juttu")
# else:
#     print("Ei niin hyvä juttu")

# H5

# Tee ohjelma, joka lukee henkilön iän ja toimii seuraavasti :

# Jos ikä < 6, niin tulostetaan "OLETPAS SINÄ NUORI JA TERÄVÄ".
# Jos ikä >= 6 ja ikä <= 80, niin tulostetaan "SUJUUHAN SE OHJELMOINTI SINULTAKIN".
# Jos ikä > 80, tulostuu "OLET IKÄÄSI NÄHDEN TAITAVA OHJELMOIJA"

# ika = int(input("Anna ikäsi: "))

# if(ika < 6):
#     print("OLETPAS SINÄ NUORI JA TERÄVÄ")
# elif(ika >= 6 and ika <= 80):
#     print("SUJUUHAN SE OHJELMOINTI SINULTAKIN")
# elif(ika > 80):
#     print("OLET IKÄÄSI NÄHDEN TAITAVA OHJELMOIJA")

# H6

# Lue käyttäjältä kaksi kokonaislukuarvoa. Tulosta suurempi arvoista näytölle. Jos luvut olivat samat, niin tulosta myös tieto siitä.

# luku1 = int(input("Anna eka luku: "))
# luku2 = int(input("Anna toka luku: "))

# if(luku1 > luku2):
#     print(f"Eka luku on suurempi: {luku1}")
# elif(luku1 < luku2):
#     print(f"Toka luku on suurempi: {luku2}")
# else:
#     print("Luvut olivat yhtä suuret")

# H7

# Lue käyttäjältä kaksi kokonaislukua. Jos niiden summa on suurempi tai yhtäkuin 100 niin tulosta "aika isot luvut". Laske summa johonkin muuttujaan ennen if-lausetta

# luku1 = int(input("Anna eka luku: "))
# luku2 = int(input("Anna toka luku: "))

# summa = luku1 + luku2

# if(summa >= 100):
#     print("Aika isot luvut")
# else:
#     print(summa)

# H8

# Lue käyttäjältä yksi merkki. Jos merkki oli iso S kirjain tulosta "iso ässä", muuten tulosta "annoit jotain muuta"

# merkki = input("Anna yksi kirjain: ")
# upperMer = merkki.upper()

# if(upperMer == 'S'):
#     print("Iso ässä")
# else:
#     print(f"Annoit jotain muuta {upperMer}")

# H9

# Lue käyttäjältä desimaaliarvo. Jos arvo oli välillä 1.25 - 5.76 niin tulosta "osui väliin".
# Jos arvo oli taas välillä 12.1 - 17.96 niin tulosta "osui toiseen väliin". Muussa tapauksessa tulosta "ei sattunut väleihin"

# desi = float(input("Anna desimaaliluku: "))

# if(desi >= 1.25 and desi <= 5.76):
#     print("Osui väliin")
# elif(desi >= 12.1 and desi <= 17.96):
#     print("Osui toiseen väliin")
# else:
#     print("Ei sattunut väleihin")

# H10

# Lue käyttäjältä kokonaisluku. Jos luku oli väliltä 3-7 tai 9-11 niin tulosta "välissä oli". Muuten tulosta "ei napsunut väliin". Mieti miten saisit molemmat ehdot yhteen if:iin

luku = int(input("Anna luku: "))

if(luku >= 3 and luku <= 7 or luku >= 9 and luku <= 11):
    print("Välissä oli")
else:
    print("Ei napsunut väliin")