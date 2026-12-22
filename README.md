# Log Analyzer – Naplóelemző

Pythonban írt parancssori program, amely beolvassa egy alkalmazás naplófájlját, összesíti a hibákat, és rövid riportot készít belőle. A riport segít gyorsan átlátni, milyen hibák fordulnak elő a leggyakrabban, és melyik órában történtek.

## Funkciók

- `INFO`, `WARN` és `ERROR` sorok megszámolása
- A 3 leggyakoribb hibaüzenet listázása darabszámmal
- Hibák óránkénti bontása
- Hibás formátumú sorok kiszűrése és megszámolása
- Riport kiírása a képernyőre és mentése a `riport.txt` fájlba
- Érthető hibaüzenet, ha a naplófájl nem található

## Futtatás

Szükséges: Python 3 (a projekt 3.14-gyel készült). Külső csomag nem kell hozzá.

```bash
cd src
python main.py
```

[uv](https://docs.astral.sh/uv/) használatával:

```bash
cd src
uv run main.py
```

A program az `src` mappában lévő `naplo.log` fájlt dolgozza fel, a riportot pedig ugyanide menti.

## A napló formátuma

Minden sor felépítése: `dátum idő szint üzenet`

```
2026-12-22 08:02:15 WARN Lassu valasz az adatbazistol
2026-12-22 08:05:40 ERROR Adatbazis kapcsolat megszakadt
2026-12-22 08:07:10 INFO Felhasznalo belepett
```

Az ettől eltérő sorokat a program kihagyja, és hibás formátumúként számolja.

## Példa a kimenetre

A mellékelt `naplo.log` fájlból készült riport:

```
=== NAPLO RIPORT ===
Osszes sor: 10
Hibas formatumu sor: 1

INFO: 3
WARN: 2
ERROR: 4

Leggyakoribb hibak:
1) Adatbazis kapcsolat megszakadt (3 db)
2) Sikertelen bejelentkezes (1 db)

Hibak orankent:
08 ora: 2 db
09 ora: 2 db
```

## Felépítés

| Fájl | Feladata |
|---|---|
| `src/main.py` | Sorok ellenőrzése, feldolgozás, riport készítése és mentése |
| `src/beolvas.py` | A naplófájl beolvasása |
| `src/naplo.log` | Minta naplófájl |

## Mit tanultam belőle

A projekt során fájlkezelést, szöveg feldarabolását, szótárral való számolást és rendezést, valamint hibakezelést gyakoroltam Pythonban.

## Tervezett bővítések

- A naplófájl nevének megadása parancssorból
- Szűrés szintre, például csak az `ERROR` sorokra
- Figyelmeztetés, ha egy órában 5-nél több hiba történt

## Készítette

Harakály Márton
