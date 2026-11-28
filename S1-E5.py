
membri = []
sarcini = []


def adauga_membru():
    nume = input("Numele membrului: ").strip()

    if not nume:
        print("Numele nu poate fi gol.")
        return

    membri.append({
        "nume": nume,
        "volum": 0,
        "sarcini": []
    })


def adauga_sarcina():
    nume = input("Denumirea sarcinii: ").strip()

    try:
        dificultate = int(input("Dificultate (1-5): "))
        durata = int(input("Durata in ore: "))

        if not nume or not 1 <= dificultate <= 5 or durata <= 0:
            print("Date invalide!")
            return

        sarcini.append({
            "nume": nume,
            "dificultate": dificultate,
            "durata": durata,
            "volum": dificultate * durata
        })

    except ValueError:
        print("Introdu valori numerice valide!")


def distribuie_sarcini():
    if not membri or not sarcini:
        print("Nu exista membri sau sarcini!")
        return

    for membru in membri:
        membru["volum"] = 0
        membru["sarcini"] = []

    sarcini_sortate = sorted(
        sarcini,
        key=lambda s: s["volum"],
        reverse=True
    )

    for sarcina in sarcini_sortate:
        membru = min(membri, key=lambda m: m["volum"])

        membru["sarcini"].append(sarcina["nume"])
        membru["volum"] += sarcina["volum"]

    print("Sarcinile au fost distribuite!")


def afiseaza_rezultate():
    for membru in membri:
        print("\nMembru:", membru["nume"])
        print("Sarcini:", ", ".join(membru["sarcini"]))
        print("Volum de munca:", membru["volum"])


while True:
    print("\n--- MENIU PRINCIPAL ---")
    print("1. Adauga membru")
    print("2. Adauga sarcina")
    print("3. Distribuie sarcinile")
    print("4. Afiseaza rezultatele")
    print("0. Iesire")

    optiune = input("Alege optiunea: ")

    if optiune == "1":
        adauga_membru()
    elif optiune == "2":
        adauga_sarcina()
    elif optiune == "3":
        distribuie_sarcini()
    elif optiune == "4":
        afiseaza_rezultate()
    elif optiune == "0":
        break
    else:
        print("Optiune invalida!")
