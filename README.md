# Quiz'Édu — site éducatif de quiz

Site statique de quiz par matière (module **Gestion de Projet & Travail Collaboratif**) : accueil, quiz express de 6 questions filtrable par matière et par énoncé, formulaire de contact et préparation de la sauvegarde locale du score.

## Équipe

- **Youssef Rejeb** — Product Owner et développement (GitHub `yrejeb3-sudo`)
- **baguettefezda** — Scrum Master et revue de code (GitHub `baguettefezda`)

## Prérequis

- Python 3.10 ou plus récent (serveur local et tests unitaires)
- Un navigateur web récent

## Lancer le site en local

La page quiz charge `data/questions.json` avec `fetch()` : elle doit être servie en HTTP (ouvrir `quiz.html` en `file://` est bloqué par le navigateur).

```bash
python3 -m http.server 8000
```

Ouvrir ensuite <http://localhost:8000>.

## Lancer les tests

```bash
python3 -m unittest discover -s tests -v
```

## Structure

`index.html` (accueil), `quiz.html` (quiz et correction), `contact.html` (formulaire), `css/style.css` (thème gris), `js/` (quiz, contact, progression), `data/questions.json` (6 questions), `outils.py` (filtrage, score, validation), `tests/` (11 tests unitaires).

## Convention de commits

**Conventional Commits** : `type(portée): sujet`, sujet à l'impératif, en minuscules, sans point final et de moins de 60 caractères. Types : `feat`, `fix`, `refactor`, `style`, `docs`, `test`, `chore`.
