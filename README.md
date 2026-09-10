# IA pour la santé menstruelle - projet éthique, inclusif et local

Ce projet est un prototype éducatif d’assistant IA pour accompagner les cycles, douleurs et besoins menstruels, avec une approche inclusive et respectueuse des données.

## Objectif

Aider une personne à :

- suivre ses cycles et symptômes ;
- repérer des tendances personnelles ;
- recevoir des conseils généraux non médicaux ;
- protéger sa vie privée grâce à des données locales ;
- obtenir des signaux d’alerte indiquant quand consulter un·e professionnel·le de santé.

> Ce projet ne remplace jamais un avis médical. Il ne pose pas de diagnostic.

## Pour qui ?

Pour toute personne concernée par les menstruations : femmes cisgenres, hommes trans, personnes non binaires, personnes intersexes, adolescentes, adultes, personnes en périménopause, etc.

## Fonctionnalités

- Données fictives réalistes dans `data/cycle_data.csv`
- Analyse de durée de cycle, douleur, humeur, flux, sommeil, stress
- Score de priorité bien-être non médical
- Recommandations générales personnalisées
- Détection de signaux d’attention : douleur très forte, saignement très abondant, cycle très court ou très long
- App Streamlit simple
- Notebook Colab prêt à lancer

## Structure

```text
ia_sante_menstruelle/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── cycle_data.csv
├── src/
│   ├── analyzer.py
│   ├── recommendations.py
│   └── privacy.py
└── notebooks/
    └── IA_sante_menstruelle_Colab.ipynb
```

## Lancer sur GitHub Codespaces ou localement

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Lancer sur Google Colab

1. Ouvrir `notebooks/IA_sante_menstruelle_Colab.ipynb`
2. Cliquer sur « Open in Colab » si le fichier est sur GitHub
3. Exécuter les cellules

## Principes éthiques

- Données locales par défaut
- Pas de compte obligatoire
- Pas de collecte cachée
- Pas de prédiction médicale risquée
- Explications simples
- Langage inclusif
- Recommandation de consultation en cas de signaux préoccupants

## Idées d’amélioration

- Export PDF personnel
- Mode hors-ligne mobile
- Chiffrement local
- Calendrier interactif
- Support multilingue
- Détection de tendances sur plusieurs mois
- Interface dédiée aux professionnel·les de santé, avec consentement explicite
