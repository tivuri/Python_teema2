# H1

# Kysy käyttäjältä kurssin arviointi (0-10). Jos käyttäjä syötti >8 niin tulosta 

# "Hieno juttu"

# muuten tulosta 

# "Paremminkin olis voinut mennä".

# Tulosta teksti muuttujasta ja muuttuja on saanut tulostettavan arvon ehdollisessa operaattorissa. Arvo 8 on sijoitettu vakioon RAJA_ARVO

# def RAJA_ARVO(): # funktiolla voidaan tehdä pythonissa vakio! Vakio sama kuin const eli muuttumaton
#     return 8

# arvio = int(input("Anna arvio kurssista (0-10): "))

# if(arvio > RAJA_ARVO()):
#     print("Hieno juttu")
# else:
#     print("Paremminkin olisi voinut mennä")

# vastine = "Hieno juttu" if arvio >= RAJA_ARVO() else "Paremminkin olisi voinut mennä"
# print(vastine)

# H2

# Lue käyttäjältä kaksi kokonaislukua ja lisäksi lue operaatio (+ tai -) joka luvuille tehdään. Jos operaatio oli annettu väärin, niin laskutoimitusta ei saa tehdä, vaan annetaan virheilmoitus!

# Esittele myös vastaus muuttuja, joka saa arvon ehdollisessa operaattorissa käyttäjän syöttämän operaation perusteella. Tulosta koko laskutoimitus lopuksi

# luku1 = int(input("Anna eka luku: "))
# luku2 = int(input("Anna toka luku: "))
# operaatio = input("Mitä luvuille tehdään? (+ tai -) ")

# if(operaatio == "+" or operaatio == "-"):
#     vastaus = luku1 + luku2 if operaatio == "+" else (luku1 - luku2)
#     print(luku1, operaatio, luku2, "=", vastaus)
# else:
#     print("Väärä operaatio")

#H3

# Lue käyttäjältä kokonaisluku. Jos annettu luku oli suurempi kuin 100, niin tulostus muuttuja saa arvokseen tekstin "iso luku", muussa tapauksessa se saa arvokseen "pieni luku"

# Tulosta lopuksi tulosta-muuttujan arvo. Käytä ehdollista operaattoria if-elsen sijaan. Arvo 100 on sijoitettu vakioon ISO_LUKU

# def ISO_LUKU(): # Muista return funktion PALAUTUKSEEN
#     return 100

# luku = int(input("Anna luku: "))

# tulostus = "Pieni luku" if luku < ISO_LUKU() else "Iso luku"

# print(tulostus)

# H4

# Anna itsellesi arvosana ohjelmoinnin osaamisesta tällä hetkellä 0-5

# Jos arvosana oli suurempi tai yhtäkuin 3, niin tulostus-muuttuja saa arvokseen "hyvä homma". Muussa tapauksessa tulostus muuttuja saa arvokseen "lisää reeniä". Käytä ehdollista operaattoria

# Tulosta lopuksi tulostus-muuttujan arvo

# arvosana = int(input("Anna arvosana itsellesi: "))

# tulostus = "Hyvä homma" if arvosana >= 3 else "Lisää reeniä"

# print(tulostus)

# H5

# Lue käyttäjältä viikonpäivän numero 1-7. Tulosta numeroa vastaavan viikonpäivän nimi switch-case tyyppisellä rakenteeaal.
# Jos käyttäjä syötti jonkun väärän numeron, niin anna joku virheilmoitus defaultissa

# choices = {1: "Maanantai", 2: "Tiistai", 3: "Keskiviikko", 4: "Torstai", 5: "Perjantai", 6: "Lauantai", 7: "Sunnuntai"}

# kysymys = int(input("Anna numero 1 ja 7 väliltä: "))

# vastaus = choices.get(kysymys, "Error")
# print(vastaus)

#H6

# Kysy käyttäjältä väsyttääkö (k/e) merkkijonotyyppiseen muuttujaan. Jos käyttäjä vastasi ’k’, niin tulosta "kohta loppuu". Jos käyttäjä vastasi ’e’, niin tulosta "Hyvä".

# Kun saat nuo toimimaan, niin lisää iso ’K’ ja ’E’ , 'kyllä', ' KYLLÄ', 'ei' ja 'EI' myös mukaan hyväksyttyihin tapauksiin. Jos mikään noista ei täsmää, niin tulosta teksti 'Vastaus ei kelpaa'

# Käytä switch-case-tyyppistä rakennetta

choices = {"k": "Kohta loppuu", "K": "Kohta loppuu", "kyllä": "Kohta loppuu", "KYLLÄ": "Kohta loppuu",
           "e": "Hyvä", "E": "Hyvä", "ei": "Hyvä", "EI": "Hyvä"}

kys = input("Väsyttääkö? (k/e): ")

vastaus = choices.get(kys, "Vastaus ei kelpaa")
print(vastaus)