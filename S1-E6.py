"""
Etapa E6 - Versiunea completa a aplicatiei
Aplicatie pentru impartirea echitabila a sarcinilor intr-o echipa.

Noutati fata de E5:
- preferintele membrilor pentru fiecare sarcina (1-5);
- algoritm LPT (Longest Processing Time) care tine cont de preferinte;
- modificarea si stergerea membrilor / sarcinilor;
- salvarea si incarcarea datelor in fisier JSON;
- raport cu gradul de echilibru al repartizarii.
"""

import json

FISIER_DATE = "date_echipa.json"
TOLERANTA = 2  # diferenta de volum acceptata pentru a respecta preferinta

membri = []
sarcini = []


# ---------------------------------------------------------------
# Logica aplicatiei (fara input/print, ca sa poata fi testata)
# ---------------------------------------------------------------

def creeaza_membru(nume):
    nume = nume.strip()
    if not nume:
        raise ValueError("Numele nu poate fi gol.")
    if any(m["nume"].lower() == nume.lower() for m in membri):
        raise ValueError("Exista deja un membru cu acest nume.")
    membru = {"nume": nume, "volum": 0, "sarcini": [], "preferinte": {}}
    membri.append(membru)
    return membru


def creeaza_sarcina(nume, dificultate, durata):
    nume = nume.strip()
    if not nume:
        raise ValueError("Denumirea sarcinii nu poate fi goala.")
    if not 1 <= dificultate <= 5:
        raise ValueError("Dificultatea trebuie sa fie intre 1 si 5.")
    if durata <= 0:
        raise ValueError("Durata trebuie sa fie pozitiva.")
    if any(s["nume"].lower() == nume.lower() for s in sarcini):
        raise ValueError("Exista deja o sarcina cu acest nume.")
    sarcina = {
        "nume": nume,
        "dificultate": dificultate,
        "durata": durata,
        "volum": dificultate * durata,
    }
    sarcini.append(sarcina)
    return sarcina


def seteaza_preferinta(nume_membru, nume_sarcina, valoare):
    if not 1 <= valoare <= 5:
        raise ValueError("Preferinta trebuie sa fie intre 1 si 5.")
    membru = gaseste(membri, nume_membru)
    sarcina = gaseste(sarcini, nume_sarcina)
    membru["preferinte"][sarcina["nume"]] = valoare


def gaseste(lista, nume):
    for element in lista:
        if element["nume"].lower() == nume.strip().lower():
            return element
    raise ValueError(f"'{nume}' nu exista.")


def sterge(lista, nume):
    element = gaseste(lista, nume)
    lista.remove(element)
    if lista is sarcini:
        for m in membri:
            m["preferinte"].pop(element["nume"], None)


def preferinta(membru, sarcina):
    # 3 = neutru, daca membrul nu si-a exprimat preferinta
    return membru["preferinte"].get(sarcina["nume"], 3)


def distribuie_sarcini():
    """
    Algoritmul LPT (Longest Processing Time):
    1. sarcinile se sorteaza descrescator dupa volum;
    2. fiecare sarcina merge la membrul cu volumul cel mai mic.
    Imbunatatire E6: dintre membrii al caror volum este aproape de
    minim (diferenta <= TOLERANTA), se alege cel cu preferinta
    cea mai mare pentru sarcina respectiva.
    """
    if not membri or not sarcini:
        raise ValueError("Nu exista membri sau sarcini!")

    for membru in membri:
        membru["volum"] = 0
        membru["sarcini"] = []

    for sarcina in sorted(sarcini, key=lambda s: s["volum"], reverse=True):
        volum_minim = min(m["volum"] for m in membri)
        candidati = [m for m in membri if m["volum"] - volum_minim <= TOLERANTA]
        ales = max(candidati, key=lambda m: (preferinta(m, sarcina), -m["volum"]))
        ales["sarcini"].append(sarcina["nume"])
        ales["volum"] += sarcina["volum"]


def statistici():
    volume = [m["volum"] for m in membri]
    total = sum(volume)
    media = total / len(volume) if volume else 0
    diferenta = max(volume) - min(volume) if volume else 0
    return {"total": total, "media": media, "diferenta": diferenta}


def salveaza(fisier=FISIER_DATE):
    with open(fisier, "w", encoding="utf-8") as f:
        json.dump({"membri": membri, "sarcini": sarcini}, f,
                  ensure_ascii=False, indent=2)


def incarca(fisier=FISIER_DATE):
    with open(fisier, encoding="utf-8") as f:
        date = json.load(f)
    membri[:] = date["membri"]
    sarcini[:] = date["sarcini"]


# ---------------------------------------------------------------
# Interfata in consola
# ---------------------------------------------------------------

def citeste_int(mesaj):
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Introdu un numar valid!")


def meniu_adauga_membru():
    creeaza_membru(input("Numele membrului: "))
    print("Membru adaugat.")


def meniu_adauga_sarcina():
    nume = input("Denumirea sarcinii: ")
    dificultate = citeste_int("Dificultate (1-5): ")
    durata = citeste_int("Durata in ore: ")
    creeaza_sarcina(nume, dificultate, durata)
    print("Sarcina adaugata.")


def meniu_preferinte():
    if not membri or not sarcini:
        print("Adauga mai intai membri si sarcini.")
        return
    membru = gaseste(membri, input("Numele membrului: "))
    print("Noteaza fiecare sarcina de la 1 (nu imi place) la 5 (preferata).")
    for sarcina in sarcini:
        actuala = preferinta(membru, sarcina)
        valoare = citeste_int(f"  {sarcina['nume']} [{actuala}]: ")
        seteaza_preferinta(membru["nume"], sarcina["nume"], valoare)
    print("Preferinte salvate.")


def meniu_listare():
    print("\nMembri:", ", ".join(m["nume"] for m in membri) or "-")
    print(f"\n{'Sarcina':<20}{'Dificultate':>12}{'Durata':>8}{'Volum':>7}")
    for s in sarcini:
        print(f"{s['nume']:<20}{s['dificultate']:>12}{s['durata']:>8}{s['volum']:>7}")


def meniu_sterge():
    tip = input("Stergi un (m)embru sau o (s)arcina? ").strip().lower()
    lista = membri if tip == "m" else sarcini if tip == "s" else None
    if lista is None:
        print("Optiune invalida!")
        return
    sterge(lista, input("Numele: "))
    print("Element sters.")


def meniu_distribuie():
    distribuie_sarcini()
    print("Sarcinile au fost distribuite!")


def meniu_rezultate():
    if not any(m["sarcini"] for m in membri):
        print("Distribuie mai intai sarcinile (optiunea 5).")
        return
    for membru in membri:
        print(f"\nMembru: {membru['nume']}")
        for nume in membru["sarcini"]:
            s = gaseste(sarcini, nume)
            print(f"  - {nume} (volum {s['volum']}, preferinta {preferinta(membru, s)})")
        print(f"  Volum total: {membru['volum']}")
    st = statistici()
    print(f"\nVolum total: {st['total']} | Medie: {st['media']:.2f} "
          f"| Diferenta max-min: {st['diferenta']}")


def meniu_salveaza():
    salveaza()
    print(f"Date salvate in {FISIER_DATE}.")


def meniu_incarca():
    incarca()
    print(f"Date incarcate din {FISIER_DATE}.")


OPTIUNI = {
    "1": ("Adauga membru", meniu_adauga_membru),
    "2": ("Adauga sarcina", meniu_adauga_sarcina),
    "3": ("Introdu preferintele unui membru", meniu_preferinte),
    "4": ("Listeaza membrii si sarcinile", meniu_listare),
    "5": ("Distribuie sarcinile", meniu_distribuie),
    "6": ("Afiseaza rezultatele", meniu_rezultate),
    "7": ("Sterge membru / sarcina", meniu_sterge),
    "8": ("Salveaza datele", meniu_salveaza),
    "9": ("Incarca datele", meniu_incarca),
}


def main():
    while True:
        print("\n--- MENIU PRINCIPAL ---")
        for cheie, (text, _) in OPTIUNI.items():
            print(f"{cheie}. {text}")
        print("0. Iesire")

        optiune = input("Alege optiunea: ").strip()
        if optiune == "0":
            break
        if optiune not in OPTIUNI:
            print("Optiune invalida!")
            continue
        try:
            OPTIUNI[optiune][1]()
        except (ValueError, FileNotFoundError, KeyError, json.JSONDecodeError) as e:
            print("Eroare:", e)


if __name__ == "__main__":
    main()
