
# Etapa E6 - Date de test

Testele 1-4 sunt preluate din etapa E5, testele 5-9 sunt noi.
Toate sunt automatizate în `test_S1_E6.py`.

## Test 1 - Distribuirea echilibrată

Membri: Andrei, Maria, Alex.

| Sarcina | Dificultate | Durata | Volum |
|---|---|---|---|
| Documentatie | 2 | 2 ore | 4 |
| Implementare | 4 | 2 ore | 8 |
| Testare | 3 | 2 ore | 6 |
| Interfata | 2 | 1 ora | 2 |
| Verificare | 1 | 2 ore | 2 |

Rezultat așteptat: volum total 22, toate sarcinile sunt atribuite,
diferența dintre volumul maxim și cel minim este cel mult 2.

## Test 2 - Echipa fără membri

Rezultat așteptat: mesaj de eroare.

## Test 3 - Dificultate invalidă

Dificultate introdusă: 7. Rezultat așteptat: datele sunt respinse.

## Test 4 - Lipsa sarcinilor

Rezultat așteptat: mesaj de eroare.

## Test 5 - Respectarea preferințelor

Membri: Andrei, Maria. Sarcini: Interfata (2×2), Baza de date (2×2).
Maria preferă Interfata (5), Andrei preferă Baza de date (5).

Rezultat așteptat: Maria primește Interfata, Andrei primește Baza de date.

## Test 6 - Preferință invalidă

Preferință introdusă: 9. Rezultat așteptat: valoarea este respinsă.

## Test 7 - Nume duplicat

Se adaugă „Andrei” și apoi „andrei”. Rezultat așteptat: al doilea este respins.

## Test 8 - Ștergerea unei sarcini

Rezultat așteptat: sarcina dispare din listă și din preferințele membrilor.

## Test 9 - Salvare și încărcare

Rezultat așteptat: după încărcare există aceiași 3 membri și 5 sarcini.
