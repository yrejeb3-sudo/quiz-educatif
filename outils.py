"""Fonctions métier partagées du site éducatif Quiz'Édu."""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable


def normaliser_texte(texte: str) -> str:
    """Retire accents et majuscules pour comparer des énoncés de questions."""
    decompose = unicodedata.normalize("NFD", texte)
    sans_accents = "".join(c for c in decompose if unicodedata.category(c) != "Mn")
    return sans_accents.lower().strip()


def filtrer_questions(questions: Iterable[dict], matiere: str = "toutes", recherche: str = "") -> list[dict]:
    """Filtre les questions par matière et par énoncé, sans tenir compte des accents."""
    terme = normaliser_texte(recherche)
    resultat = []
    for q in questions:
        if matiere not in ("", "toutes") and q.get("matiere") != matiere:
            continue
        if terme and terme not in normaliser_texte(q.get("enonce", "")):
            continue
        resultat.append(q)
    return resultat


def valider_email(courriel: str) -> bool:
    """Vérifie la présence d'une partie locale, d'une arobase et d'un domaine complet."""
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", courriel.strip()))


def calculer_score(reponses: dict, questions: Iterable[dict]) -> int:
    """Compte les bonnes réponses en bornant le score entre 0 et le nombre de questions."""
    questions = list(questions)
    score = sum(1 for q in questions if reponses.get(str(q["id"])) == q.get("bonne_reponse"))
    return max(0, min(score, len(questions)))


def est_reussi(score: int, total: int, seuil: float = 0.6) -> bool:
    """Indique si le score atteint le seuil de réussite (60 % par défaut)."""
    return total > 0 and score / total >= seuil
