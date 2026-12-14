eszkozok = [['switch', 242, 7], ['Balint', 245, 9], ['huba', 221, 2], ['zolta(hub)', 121, 5]]
"""
eszkozszam = int(input("Add meg az eszköznek a számát: "))
 
for i in range(eszkozszam):
    eszkoznev = input("Eszköznév: ")
    hosztcím = int(input("Add meg az IP-cím utolsó számát: "))
    hasznalat = int(input("Hány hónapja van használatban: "))
    eszkozok.append([eszkoznev, hosztcím, hasznalat])
print(eszkozok)

# 2. feladat
for i in range(len(eszkozok)):
    print(eszkozok[i][0], end=" -> ")
    print("192.168.1", eszkozok[i][1], sep=".", end=" ")
    print("(", eszkozok[i][2], " hónap)", sep="")

"""

#3. Feladat
max = eszkozok[0][2]
maxi = 0
for i in range(1, len(eszkozok)):
    if max < eszkozok[i][2]:
        max = eszkozok[i][2]
        maxi = i
print("Legrégebbi eszköz:", eszkozok[maxi][0])