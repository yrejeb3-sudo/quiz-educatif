const formulaire = document.getElementById("formulaire-contact");
const courriel = document.getElementById("courriel");
const retour = document.getElementById("retour");

function validerEmail(valeur) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(valeur.trim());
}

if (formulaire) {
  formulaire.addEventListener("submit", (evenement) => {
    evenement.preventDefault();
    if (!validerEmail(courriel.value)) {
      retour.className = "message-erreur";
      retour.textContent = "Veuillez saisir une adresse courriel complète (ex. nom@domaine.tn).";
      return;
    }
    retour.className = "message-succes";
    retour.textContent = "Merci, votre message a bien été transmis à l'équipe pédagogique.";
    formulaire.reset();
  });
}
