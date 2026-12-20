# Aplicație pentru împărțirea echitabilă a sarcinilor într-o echipă

Practica de specialitate 1, anul II, Informatică · UTCN, Centrul Universitar Nord din Baia Mare  
Student: Ursan Cătălin Dumitru · Coordonator: conf. univ. dr. Cosmin Nicolae Sabo  
Tema nr. 8: problema repartizării rezolvată cu un algoritm cunoscut; interfață pentru introducerea preferințelor.

## Descriere

Aplicația împarte automat sarcinile unei echipe astfel încât volumul de muncă
(dificultate × durată) să fie echilibrat, ținând cont și de preferințele membrilor.
Repartizarea folosește algoritmul LPT (Longest Processing Time), completat cu preferințele.

## Conținutul depozitului

| Fișier / folder | Conținut |
|---|---|
| `S1-E6.py` | versiunea curentă a aplicației (etapa E6) |
| `test_S1_E6.py` | testele automate (9 teste, `unittest`) |
| `README_E6.md`, `Teste_E6.md` | descrierea etapei E6 și datele de test |
| `S1-E4.py`, `S1-E5.py`, `README_E5.md`, `Teste_E5.md` | versiunile din etapele anterioare |
| `caiet/` | caietul de practică (LaTeX, compilat cu XeLaTeX) |
| `prezentare/` | prezentarea pentru colocviu (LaTeX Beamer) |
| `.github/workflows/caiet.yml` | compilează caietul și prezentarea și le publică la Releases la fiecare etichetă |
| `Plan_practica.md` | planul temei |

## Rulare

```
py S1-E6.py          # aplicația
py test_S1_E6.py     # testele automate
```

## Etape

Fiecare etapă este marcată cu o etichetă (`S1-E1` … `S1-E7`). La fiecare etichetă,
GitHub compilează automat caietul și prezentarea și le publică la
[Releases](https://github.com/UrsanCatalin09/Practica/releases) ca `Caiet-S1-Ex.pdf` și `Prezentare-S1-Ex.pdf`.

Versiunea curentă: **S1-E6**.
