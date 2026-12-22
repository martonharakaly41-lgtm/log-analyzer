#!/usr/bin/env python3

"""
Készitette: Harakály Márton

Projekt:
Egy alkalmazás naplófájlba írja, mi történik vele majd a
program, amely beolvassa ezt a fájlt, összesíti a
hibákat, és riportot készít egy alkalmazástámogatónak.

A program beolvassa egy alkalmazás naplófájlját,
összesíti a hibákat, és riportot készít.
"""

from beolvas import beolvas

def hibas(sor):
    adatok = sor.split()
    if len(adatok) < 4:
        return True

    datum = adatok[0]
    ido = adatok[1]
    szint = adatok[2]
    uzenet = " ".join(adatok[3:])
    if len(datum.split("-")) != 3:
        return True
    if len(ido.split(":")) != 3:
        return True
    if not (szint in {"INFO", "WARN", "ERROR"}):
        return True
    if len(uzenet) == 0:
        return True

    return False


def feldolgozas(file):
    hibas_sorok = 0
    sorok_szam = 0

    info_szam = 0
    warn_szam = 0
    error_szam = 0

    error_uzenetek = {}
    ora_szintek = {}

    file_sorok = file.split("\n")
    for sor in file_sorok:
        sorok_szam += 1
        if (hibas(sor)):
            hibas_sorok += 1
            continue
        else:
            adatok = sor.split()
            datum = adatok[0]
            ido = adatok[1]
            szint = adatok[2]

            sb = []
            for i in range(3, len(adatok)):
                sb.append(adatok[i])
            uzenet = " ".join(sb)

            if szint == "INFO":
                info_szam += 1
            elif szint == "WARN":
                warn_szam += 1
            elif szint == "ERROR":
                error_szam += 1
                if uzenet in error_uzenetek:
                    error_uzenetek[uzenet] += 1
                else:
                    error_uzenetek[uzenet] = 1
                ora = ido.split(":")[0]
                if ora in ora_szintek:
                    ora_szintek[ora] += 1
                else:
                    ora_szintek[ora] = 1

    leggyakoribb = sorted(error_uzenetek, key=error_uzenetek.get, reverse=True)[:3]

    res = ""
    res += "=== NAPLO RIPORT ===\n"
    res += "Osszes sor: " + str(sorok_szam) + "\n"
    res += "Hibas formatumu sor: " + str(hibas_sorok) + "\n\n"
    res += "INFO: " + str(info_szam) + "\n"
    res += "WARN: " + str(warn_szam) + "\n"
    res += "ERROR: " + str(error_szam) + "\n\n"
    res += "Leggyakoribb hibak:" + "\n"

    sorszam = 1
    for i in leggyakoribb:
        res += str(sorszam) + ") " + i + " (" + str(error_uzenetek[i]) + " db)"+ "\n"
        sorszam += 1
    res += "\nHibak orankent:\n"
    for j in ora_szintek.keys():
        res += j + " ora: " + str(ora_szintek[j]) + " db"+ "\n"
    return res


def riport_ment(riport):
    try:
        with open("riport.txt", "w", encoding = "utf-8") as f:
            f.write(riport)
    except FileNotFoundError as e:
        print("Hiba: A kimeneti riport file-t nem sikerult letrehozni!")

def main():
    file = beolvas("naplo.log")
    if file == None:
        return 1
    riport = feldolgozas(file)
    print(riport)
    riport_ment(riport)

if __name__ == '__main__':
    main()

