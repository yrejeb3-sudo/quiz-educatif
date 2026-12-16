"""Fonctions métier partagées du site éducatif Quiz'Édu."""
from __future__ import annotations

import re
from typing import Iterable


def filtrer_questions(questions: Iterable[dict], matiere: str = "toutes", recherche: str = "") -> list[dict]:
    """Filtre les questions par matière et par énoncé."""
    terme = recherche.strip().lower()
    resultat = []
    for q in questions:
        if matiere not in ("", "toutes") and q.get("matiere") != matiere:
            continue
        if terme and terme not in q.get("enonce", "").lower():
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
