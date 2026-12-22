#!/usr/bin/env python3

from logging import exception

def beolvas(file_name):
    try:
        with open(file_name, encoding="utf-8") as f:
            sb = []
            for sor in f:
                sb.append(sor)
        return "".join(sb)
    except FileNotFoundError as e:
        print("Hiba: Nem talalhato a file!")