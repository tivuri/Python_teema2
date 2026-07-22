# H1

# Tulosta for-silmukalla seuraavasti:

#     1, 2, 3, 4, 5, 6, 7, 8, 9, 10

# HUOM! 10 jälkeen ei pilkkua...


for luku in range(1,10):
    if(luku < 9):
        print(luku, end=', ')
    else:
        print(luku)

print("-----------")
# H2

# Tulosta for silmukassa luvut 10...1 allekkain

for luku in range(10, 0, -1):
    print(luku)


print("---------")
# H3

# Tulosta for-silmukalla käyttäjältä kysytyn luvun 10-kertotaulu

# kerroin = int(input("Anna luku mikä kerrotaan kymmenellä: "))

# for luku in range(1, 11):
#     print(f"luku: {luku * kerroin}")


# H4

# Tulosta for-silmukan avulla seuraavasti:

 
# 2   *   9   =   18

# 3   *   8   =   24

# 4   *   7   =   28

# ---

# 8   *   3   =   24

# Voi tehdä useammalla tavalla

luku = 2
kerroin = 9

for luku in range(2, 9): #kakkosesta lähtee ja kahdeksaan loppuu
    print(f"{luku} * {kerroin} = {luku * kerroin}")
    kerroin -= 1

print("-----------")

# H5

# Lue käyttäjältä 5 kokonaislukua for-silmukassa väliltä 1-20. Luku on kysyttävä uudestaan, jos se annettiin väärin. Tulosta lopuksi pienin ja suurin syötetyistä luvuista

# pienin = 9999999
# suurin = -9999999

# for luku in range(1, 6):
#     syote = int(input("Anna luku väliltä 1-20: "))
    
#     pienin = syote if (syote < pienin) else pienin
#     suurin = syote if (syote > suurin) else suurin

# print(f"Pienin oli {pienin} ja suurin oli {suurin}")


# H6

# Tulosta for-silmukassa seuraavasti

# 1

#   2

#     3

#       4

#         5

#           6

#             7

for luku in range(1, 8):
    for vali in range(1, luku+1):
        print(" ", end=" ")
    print(luku)


# H7

# Lue käyttäjältä kuusi arvoa väliltä 1-5 for-silmukassa. Jos käyttäjä ei antanut lukua oikein niin arvo on kysyttävä uudestaan. Kaatumista ei vielä tarvitse hanskata. Tulosta lopuksi lukujen tulo näytölle
tulo = 1

for luku in range(1,7):
    while True:
        syote = int(input("Anna kuusi lukua 1-5 väliltä: "))
        if(syote < 6 and syote > 0):
            tulo *= syote
            break
        else:
            print("Väärä luku koita uudestaan!")
    print(tulo)
    