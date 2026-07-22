
# if(ehto):
#     jotain
#     jotain

# ika = float(input("Anna ikäsi: "))

# if(ika >= 18):
#     print("Olet täysi-ikäinen")

# elif(ika == 31):
#     print("Onneks olkoon voitit")

# else:
#     print("Et ole täysi-ikäinen")


choices = {'1': 'Tammikuu', '2': 'Helmikuu', '3': 'Maaliskuu', '4': 'Huhtikuu'} # Aalto sulkeista tietää että kyseessä on dictionary lista

result = choices.get('5', 'Unknown') # Unknown perässä on vähän kuin virhe tsekkaus jos käyttäjä valitsee numeron joka ei ole listassa niin palauttaa "unknown"
print(result)

# choices = {0: 'Hylätty', 1: 'Tyydyttävä', 2: 'Tyydyttävä', 3: 'Hyvä', 4: 'Hyvä', 5: 'Kiitettävä'}
# arvosana = int(input())
# result = choices.get(arvosana, 'Error')
# print(f"Sait kurssista {result}")

z = 0

while(z < 10):
    print('Kierros (z)', z)

    if(z % 2 == 0):
        print("Kahdella jaolliset ovat: ", z)

    z += 1

for kuukausi in range(12, 0, -1):
    print(kuukausi)


print("10 * 10 matriisi")

for a in range(1, 11):
    print(a, end = '')
    for b in range(1, 11):
        print(f"{(a * b): 4d}", end = ' ')
    print()