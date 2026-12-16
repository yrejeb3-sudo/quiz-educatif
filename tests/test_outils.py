import unittest

from outils import calculer_score, est_reussi, filtrer_questions, valider_email

QUESTIONS = [
    {"id": 1, "matiere": "Mathématiques", "enonce": "Combien font 7 × 8 ?", "bonne_reponse": 1},
    {"id": 2, "matiere": "Mathématiques", "enonce": "Quelle est la fraction égale à 0,75 ?", "bonne_reponse": 2},
    {"id": 3, "matiere": "Français", "enonce": "Quel est le participe passé du verbe « prendre » ?", "bonne_reponse": 0},
    {"id": 4, "matiere": "Histoire-Géographie", "enonce": "En quelle année la Tunisie devient-elle indépendante ?", "bonne_reponse": 1},
]


class TestFiltrage(unittest.TestCase):
    def test_filtre_par_matiere(self):
        self.assertEqual(len(filtrer_questions(QUESTIONS, "Mathématiques")), 2)
    def test_recherche_ignore_accents_et_casse(self):
        self.assertEqual(filtrer_questions(QUESTIONS, "toutes", "INDEPENDANTE")[0]["id"], 4)
    def test_combinaison_matiere_et_recherche(self):
        self.assertEqual(filtrer_questions(QUESTIONS, "Mathématiques", "fraction")[0]["id"], 2)


class TestScore(unittest.TestCase):
    def test_aucune_reponse(self):
        self.assertEqual(calculer_score({}, QUESTIONS), 0)
    def test_toutes_bonnes(self):
        self.assertEqual(calculer_score({"1": 1, "2": 2, "3": 0, "4": 1}, QUESTIONS), 4)
    def test_reponses_melangees(self):
        self.assertEqual(calculer_score({"1": 1, "2": 0, "3": 0, "4": 2}, QUESTIONS), 2)
    def test_score_plafonne_au_total(self):
        self.assertEqual(calculer_score({"1": 1, "2": 2}, QUESTIONS[:1]), 1)


class TestReussite(unittest.TestCase):
    def test_seuil_atteint(self):
        self.assertTrue(est_reussi(4, 6))
    def test_seuil_non_atteint(self):
        self.assertFalse(est_reussi(2, 6))


class TestContact(unittest.TestCase):
    def test_email_valide(self):
        self.assertTrue(valider_email("youssef@quiz-edu.tn"))
    def test_email_sans_arobase(self):
        self.assertFalse(valider_email("youssef.quiz-edu.tn"))


if __name__ == "__main__":
    unittest.main()
