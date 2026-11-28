
membri = []
sarcini = []


def adauga_membru(nume):
    membri.append({
        "nume": nume,
        "volum": 0,
        "sarcini": []
    })


def adauga_sarcina(nume, dificultate):
    sarcini.append({
        "nume": nume,
        "dificultate": dificultate
    })


def distribuie_sarcini():
    if not membri:
        print("Nu exista membri in echipa!")
        return

    for membru in membri:
        membru["volum"] = 0
        membru["sarcini"] = []

    sarcini_sortate = sorted(
        sarcini,
        key=lambda s: s["dificultate"],
        reverse=True
    )

    for sarcina in sarcini_sortate:
        membru = min(membri, key=lambda m: m["volum"])

        membru["sarcini"].append(sarcina["nume"])
        membru["volum"] += sarcina["dificultate"]


def afiseaza_rezultate():
    print("\nDistribuirea sarcinilor:")

    for membru in membri:
        print("\nMembru:", membru["nume"])
        print("Sarcini:", ", ".join(membru["sarcini"]))
        print("Volum de munca:", membru["volum"])


adauga_membru("Andrei")
adauga_membru("Maria")
adauga_membru("Alex")

adauga_sarcina("Documentatie", 5)
adauga_sarcina("Implementare", 4)
adauga_sarcina("Testare", 3)
adauga_sarcina("Interfata", 2)
adauga_sarcina("Verificare", 1)

distribuie_sarcini()
afiseaza_rezultate()
