#bejelentkezesi_adatok = []
bejelentkezesi_adatok = ['krisz', 5, 'milán', 1, 'huncut.tibi', 198]

"""MINTA
        krisz, 3, milán, 15, tibi, 198              
"""

# BEOLVASAS
'''
felhasznalok_szama = int(input("Add meg a felhasználók számát: "))

if felhasznalok_szama <= 1:
    pass
else:
    pass

for i in range(felhasznalok_szama):
    nev = input("Add meg a felhasználó nevét: ")
    bejelentkezesi_adatok.append(nev)
    kiserlet_szama = int(input("Add meg a sikertelen belépési kísérletek számát: "))
    bejelentkezesi_adatok.append(kiserlet_szama)
'''

#1.f
for i in range(0, len(bejelentkezesi_adatok), 2):
    print(bejelentkezesi_adatok[i], bejelentkezesi_adatok[i+1], sep=";")


#2.f
print("Gyanús fiókok: ", end="")
db = 0
# A)
for i in range(0, len(bejelentkezesi_adatok), 2):
    if bejelentkezesi_adatok[i+1] >= 3:
        db += 1
        if i < len(bejelentkezesi_adatok) - 2:
            print(bejelentkezesi_adatok[i], end=" | ")
        else:
            print(bejelentkezesi_adatok[i], end="!\n")

print("Összesen:", db, "db")


# B)
'''
rosszalkodok = []

for i in range(0, len(bejelentkezesi_adatok), 2):
    if bejelentkezesi_adatok[i+1] >= 3:
        rosszalkodok.append(bejelentkezesi_adatok[i])

print(' | '.join(rosszalkodok), end="!")
'''

