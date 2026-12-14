# Hálózati eszközök leltára

Az iskola informatikai termének leltárát kell elkészíteni.

## 1. feladat
Kérd be az eszközök számát, majd minden eszközhöz az eszköz nevét, az IP-címének utolsó számát (0-255 közötti egész szám), és azt, hogy hány hónapja van használatban.
**Megjegyzés**: A feladat elvégzése után készíthet egy előre feltöltött listát, hogy ne kelljen minden futtatás előtt adatbevitelt végrehajtani!

## 2. feladat
A program írja ki az egyes eszközöket egy-egy sorban név -> 192.168.1.X (Y hónap) formátumban.

## 3. feladat
A program írja ki a legrégebb óta használt eszköz nevét.

## 4. feladat
A program írja ki hány eszköznek van 100-nál nagyobb IP-végződése.

## 5. feladat
A program írja ki az összes IP-végződést egy sorban, pontokkal elválasztva, mintha egy hosszú cím lenne (pl. 12.45.200.).
A sor végére pedig ne kerüljön a [vége] szöveg.


***Példa kimenet:***
```Python
Router -> 192.168.1.1 (36 hónap)
Printer -> 192.168.1.45 (12 hónap)
...
Legrégebbi eszköz: Router
100 feletti végződés: 1 db
1.45.200.[vége]
```

