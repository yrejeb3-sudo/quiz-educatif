const form = document.getElementById("formulaire-quiz");
const conteneur = document.getElementById("questions");
const resultat = document.getElementById("resultat");
const matiere = document.getElementById("matiere");
const recherche = document.getElementById("recherche");
const compteur = document.getElementById("compteur");
const reinitialiser = document.getElementById("bouton-reinitialiser");
let toutesLesQuestions = [];
let questionsAffichees = [];

function echapperHtml(valeur) {
  return String(valeur).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;").replaceAll("'", "&#039;");
}

function afficherQuestions(questions) {
  if (!conteneur) return;
  questionsAffichees = questions;
  if (compteur) compteur.textContent = `${questions.length} question(s) affichée(s)`;
  if (questions.length === 0) {
    conteneur.innerHTML = '<p class="matiere">Aucune question ne correspond à votre recherche.</p>';
    return;
  }
  conteneur.innerHTML = questions.map((q) => `
    <fieldset class="carte-question" data-id="${q.id}">
      <legend>${echapperHtml(q.enonce)}</legend>
      <p class="matiere">${echapperHtml(q.matiere)}</p>
      ${q.choix.map((choix, index) => `<label><input type="radio" name="q${q.id}" value="${index}"> ${echapperHtml(choix)}</label>`).join("")}
    </fieldset>`).join("");
}

function afficherCorrection(questions) {
  let score = 0;
  questions.forEach((q) => {
    const champ = conteneur.querySelector(`fieldset[data-id="${q.id}"]`);
    const coche = form.querySelector(`input[name="q${q.id}"]:checked`);
    const juste = coche && Number(coche.value) === q.bonne_reponse;
    if (juste) score += 1;
    if (champ) {
      champ.querySelectorAll(".correction").forEach((n) => n.remove());
      const bloc = document.createElement("div");
      bloc.className = "correction";
      bloc.textContent = `${juste ? "Bonne réponse" : "Réponse incorrecte"} — ${q.choix[q.bonne_reponse]} : ${q.explication}`;
      champ.appendChild(bloc);
    }
  });
  score = Math.max(0, Math.min(score, questions.length));
  if (resultat) {
    const reussi = questions.length > 0 && score / questions.length >= 0.6;
    resultat.className = reussi ? "message-succes" : "message-erreur";
    resultat.textContent = `Score : ${score} / ${questions.length} — ${reussi ? "quiz réussi" : "à revoir"}.`;
  }
}

function normaliserTexte(texte) {
  return String(texte).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
}

function filtrerQuestions(questions, critere, terme) {
  const rechercheTexte = normaliserTexte(terme);
  return questions.filter((q) => {
    const matiereOk = critere === "toutes" || q.matiere === critere;
    const enonceOk = rechercheTexte === "" || normaliserTexte(q.enonce).includes(rechercheTexte);
    return matiereOk && enonceOk;
  });
}

function appliquerFiltres() {
  const critere = matiere ? matiere.value : "toutes";
  const terme = recherche ? recherche.value : "";
  afficherQuestions(filtrerQuestions(toutesLesQuestions, critere, terme));
}

fetch("data/questions.json").then((reponse) => reponse.json()).then((questions) => {
  toutesLesQuestions = questions;
  afficherQuestions(questions);
}).catch(() => { if (conteneur) conteneur.innerHTML = "<p>Impossible de charger les questions.</p>"; });

if (form) form.addEventListener("submit", (evenement) => { evenement.preventDefault(); afficherCorrection(questionsAffichees); });
if (reinitialiser) reinitialiser.addEventListener("click", () => {
  form.reset();
  if (resultat) resultat.textContent = "";
  conteneur.querySelectorAll(".correction").forEach((n) => n.remove());
});
if (matiere) matiere.addEventListener("change", appliquerFiltres);
if (recherche) recherche.addEventListener("input", appliquerFiltres);
