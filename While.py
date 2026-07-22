# H1

# Tulosta luvut 2....17 allekkain while-silmukassa

alku = 2

while(alku < 18):
    print(alku)
    alku += 1

print("--------------")
# H2

# Tulosta luvut 29...5 allekkain while-silmukassa

alku = 29

while(alku > 4):
    print(alku)
    alku -= 1

print("---------------")
# H3

# Tulosta while-silmukassa luvut -3....9 kolmen välein pilkulla eroteltuna samalle riville.

alku = -3

while(alku <= 9):
    if(alku == 9):
        print(alku)
    else:
        print(alku, end=', ')
    alku += 3

# H4

# Laita while-silmukka pyörimään 1-100 yhden välein. Tulosta vain kaikki kolmella (3) jaolliset luvut allekkain

alku = 1

while(alku <= 100):
    if(alku % 3 == 0):
        print(alku)
    alku += 1

print("-----------")
# H5

# Lue käyttäjältä 7 lukua while-silmukassa (siis yksi luku per kierros). Tulosta lopuksi mikä oli syötetyistä luvuista se kaikista pienin ja mikä kaikista suurin

# H6
# Tulosta while-silmukassa allekkain seuraavasti

# 2
# 3
# 5
# 8
# 12
# 17
# 23

# Ja ei saa tulostaa niin, että whilen sisällä on if-viidakko, jossa vain tietyillä arvoilla tulostetaan...

laskuri = 2
kasvatus = 1

while(laskuri <= 23):
    print(laskuri)
    laskuri += kasvatus
    kasvatus += 1