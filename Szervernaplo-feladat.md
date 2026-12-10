# Szerver bejelentkezési napló

A rendszergazda a szerverre bejelentkező felhasználók neveit és a belépési kísérletek számát rögzíti.

# 0. feladat
A program kérje be, hogy hány felhasználót szeretnénk rögzíteni (n).
Ezután minden felhasználóhoz kérje be a felhasználónevet és a sikertelen belépési kísérletek számát.

## 1. feladat
A program írja ki soronként a felhasználókat felhasználónév;kísérletek formátumban.

## 2. feladat
Egyetlen sorban, szóközök nélkül, '|' jellel elválasztva írja ki azoknak a felhasználóknak a nevét, akiknél a sikertelen kísérletek száma 3 vagy több (gyanús fiókok), a sor végére pedig ! jelet tegyen.
Írja ki azt is, hogy hány gyanús fiók van.



***Példa kimenet:***
```Python
kiss.pista;1
nagy.eva;5

Gyanús fiókok: nagy.eva | teszt.elek!
Összesen: 2 db
```


