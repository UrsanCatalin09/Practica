
## Etapa E6 – Versiunea completă a aplicației

În această etapă aplicația a fost completată cu funcționalitățile
rămase din planul de practică și a fost îmbunătățită structura codului.

### Funcționalități noi

- Introducerea preferințelor fiecărui membru pentru fiecare sarcină
  (scară de la 1 la 5; dacă nu este introdusă, preferința este 3).
- Algoritm de repartizare îmbunătățit: algoritmul LPT
  (Longest Processing Time), care ține cont și de preferințe.
- Modificarea listelor: ștergerea unui membru sau a unei sarcini.
- Salvarea și încărcarea datelor din fișierul `date_echipa.json`.
- Raport final: volumul fiecărui membru, media și diferența
  dintre volumul maxim și cel minim.
- Validări suplimentare: nume duplicate, preferințe invalide.

### Algoritmul de repartizare

1. Volumul unei sarcini = dificultate × durată.
2. Sarcinile se sortează descrescător după volum.
3. Fiecare sarcină se atribuie membrului cu volumul cel mai mic.
4. Dacă mai mulți membri au volume apropiate (diferență de cel mult 2),
   sarcina merge la cel care o preferă cel mai mult.

Astfel repartizarea rămâne echilibrată, dar membrii primesc,
pe cât posibil, sarcinile preferate.

### Structura codului

Logica aplicației (validare, repartizare, salvare) este separată
de interfața din consolă, ceea ce permite testarea automată.

### Rulare

```
py S1-E6.py          # aplicația
py test_S1_E6.py     # testele automate
```

### Testare

Cele 9 teste automate din `test_S1_E6.py` trec. Cazurile de test
sunt descrise în `Teste_E6.md`.

Versiunea proiectului: S1-E6.
