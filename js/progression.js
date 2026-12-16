const CLE_PROGRESSION = "quiz-edu-progression";

function lireProgression() {
  try {
    return JSON.parse(localStorage.getItem(CLE_PROGRESSION)) || [];
  } catch (erreur) {
    return [];
  }
}

function enregistrerProgression(score, total) {
  const historique = lireProgression();
  historique.push({ score, total, date: new Date().toISOString() });
  localStorage.setItem(CLE_PROGRESSION, JSON.stringify(historique));
  return historique.length;
}
