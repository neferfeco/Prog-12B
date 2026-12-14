# Hálózati eszközök leltára

Az iskola informatikai termének leltárát kell elkészíteni.

## 1. feladat
Kérd be az eszközök számát, majd minden eszközhöz az eszköz nevét, az IP-címének utolsó értékét (hosztcím: 0-255 közötti egész szám), és azt, hogy hány hónapja van használatban.
**Megjegyzés**: A feladat elvégzése után készíthetsz egy előre feltöltött listát, hogy ne kelljen minden futtatás előtt adatbevitelt végrehajtani!

## 2. feladat
A program írja ki az egyes eszközöket egy-egy sorban a minta szerint!

## 3. feladat
A program írja ki a legrégebb óta használt eszköz nevét a minta szerint.

## 4. feladat
A program írja ki hány eszköznek 100-nál nagyobb a hosztcíme.

## 5. feladat
A program írja ki az összes hosztcímet egy sorban, pontokkal elválasztva, mintha egy hosszú cím lenne (pl. 12.45.200.)!
A sor végére kerüljön a [vége] szöveg.


***MINTA:***
```Python
Router -> 192.168.40.1 (36 hónap)
Printer -> 192.168.40.45 (12 hónap)
...
Legrégebbi eszköz: Router
100 feletti végződés: 2 db
1.45.200.[vége]
```

