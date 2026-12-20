"""Teste automate pentru etapa E6. Rulare: py test_S1_E6.py"""

import importlib.util
import os
import tempfile
import unittest

_cale = os.path.join(os.path.dirname(os.path.abspath(__file__)), "S1-E6.py")
_spec = importlib.util.spec_from_file_location("aplicatie", _cale)
app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(app)


class TestAplicatie(unittest.TestCase):

    def setUp(self):
        app.membri.clear()
        app.sarcini.clear()

    def adauga_date_test1(self):
        for nume in ("Andrei", "Maria", "Alex"):
            app.creeaza_membru(nume)
        app.creeaza_sarcina("Documentatie", 2, 2)
        app.creeaza_sarcina("Implementare", 4, 2)
        app.creeaza_sarcina("Testare", 3, 2)
        app.creeaza_sarcina("Interfata", 2, 1)
        app.creeaza_sarcina("Verificare", 1, 2)

    def test_1_distribuire_echilibrata(self):
        self.adauga_date_test1()
        app.distribuie_sarcini()
        st = app.statistici()
        self.assertEqual(st["total"], 22)
        self.assertLessEqual(st["diferenta"], 2)
        toate = sorted(s for m in app.membri for s in m["sarcini"])
        self.assertEqual(toate, sorted(s["nume"] for s in app.sarcini))

    def test_2_echipa_fara_membri(self):
        app.creeaza_sarcina("Testare", 3, 2)
        with self.assertRaises(ValueError):
            app.distribuie_sarcini()

    def test_3_dificultate_invalida(self):
        with self.assertRaises(ValueError):
            app.creeaza_sarcina("Testare", 7, 2)

    def test_4_lipsa_sarcinilor(self):
        app.creeaza_membru("Andrei")
        with self.assertRaises(ValueError):
            app.distribuie_sarcini()

    def test_5_preferintele_sunt_respectate(self):
        app.creeaza_membru("Andrei")
        app.creeaza_membru("Maria")
        app.creeaza_sarcina("Interfata", 2, 2)
        app.creeaza_sarcina("Baza de date", 2, 2)
        app.seteaza_preferinta("Maria", "Interfata", 5)
        app.seteaza_preferinta("Andrei", "Baza de date", 5)
        app.distribuie_sarcini()
        self.assertEqual(app.gaseste(app.membri, "Maria")["sarcini"], ["Interfata"])
        self.assertEqual(app.gaseste(app.membri, "Andrei")["sarcini"], ["Baza de date"])

    def test_6_preferinta_invalida(self):
        app.creeaza_membru("Andrei")
        app.creeaza_sarcina("Testare", 3, 2)
        with self.assertRaises(ValueError):
            app.seteaza_preferinta("Andrei", "Testare", 9)

    def test_7_nume_duplicat(self):
        app.creeaza_membru("Andrei")
        with self.assertRaises(ValueError):
            app.creeaza_membru("andrei")

    def test_8_stergere_sarcina(self):
        app.creeaza_membru("Andrei")
        app.creeaza_sarcina("Testare", 3, 2)
        app.seteaza_preferinta("Andrei", "Testare", 4)
        app.sterge(app.sarcini, "Testare")
        self.assertEqual(app.sarcini, [])
        self.assertEqual(app.membri[0]["preferinte"], {})

    def test_9_salvare_si_incarcare(self):
        self.adauga_date_test1()
        fisier = os.path.join(tempfile.mkdtemp(), "date.json")
        app.salveaza(fisier)
        app.membri.clear()
        app.sarcini.clear()
        app.incarca(fisier)
        self.assertEqual(len(app.membri), 3)
        self.assertEqual(len(app.sarcini), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
