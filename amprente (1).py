# amprente.py - forensics: tip dupa magic bytes + amprenta SHA-256, cu with
import argparse
import hashlib
import os

# Semnaturi fixe (magic bytes) de la inceputul fisierelor
MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


def tip(head):
    """Tipul dupa primii octeti; 'necunoscut' daca nu se potriveste nimic."""
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"           # DUPA bucla, nu inauntru


def amprenta_fisier(cale):
    """Fisa unui fisier: nume, tip, amprenta SHA-256 (primele 16 caractere)."""
    with open(cale, "rb") as f:   # "rb" = binar; with = inchide singur
        date = f.read()
    return {"nume": os.path.basename(cale),
            "tip": tip(date[:8]),
            "sha256": hashlib.sha256(date).hexdigest()[:16]}


def scaneaza(folder):
    """Amprenteaza fiecare fisier din folder, in ordine alfabetica."""
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    a = p.parse_args()
    for f in scaneaza(a.folder):
        print(f"{f['nume']:14} {f['tip']:11} {f['sha256']}")


if __name__ == "__main__":
    main()
