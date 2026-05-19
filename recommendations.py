"""Recommandations générales non médicales.

Aucune recommandation ne constitue un diagnostic ou une prescription.
"""

from __future__ import annotations


def generate_recommendations(row: dict) -> list[str]:
    pain = int(row.get("pain_level", 0))
    stress = int(row.get("stress_level", 0))
    sleep = float(row.get("sleep_hours", 0))
    flow = str(row.get("flow_level", "")).lower()
    cycle_length = int(row.get("cycle_length", 0))

    tips: list[str] = []

    if pain >= 8:
        tips.append("Douleur très élevée : envisager de consulter un·e professionnel·le de santé, surtout si cela se répète.")
    elif pain >= 5:
        tips.append("Douleur modérée : chaleur douce, repos, hydratation et suivi des déclencheurs peuvent aider.")
    else:
        tips.append("Douleur faible : continuer à observer les tendances personnelles sans inquiétude particulière.")

    if flow == "heavy":
        tips.append("Flux abondant : surveiller la fatigue, l’essoufflement ou les étourdissements; consulter si le flux devient inhabituel.")

    if sleep < 6:
        tips.append("Sommeil court : privilégier une soirée calme, une routine douce et limiter les surcharges si possible.")

    if stress >= 7:
        tips.append("Stress élevé : respirations lentes, marche légère, soutien social ou pauses peuvent être utiles.")

    if cycle_length < 21 or cycle_length > 35:
        tips.append("Cycle hors de la plage habituelle de 21 à 35 jours : noter la tendance et consulter si cela persiste ou inquiète.")

    tips.append("Note éthique : l’app accompagne l’observation personnelle, mais ne remplace jamais un avis médical.")
    return tips
