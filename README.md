# Analyse du taux de change USD/CDF en République démocratique du Congo (2017–2026)

**Projet d'analyse de données financières — Data Analytics**

---

## 1. Présentation du projet

Ce projet porte sur l'analyse de l'évolution du taux de change entre le dollar américain (USD) et le franc congolais (CDF), à partir des données historiques publiées par la Banque Centrale du Congo (BCC).

L'objectif est d'étudier le comportement du taux de change sur la période 2017–2026, d'identifier les principales tendances, de mesurer l'ampleur des variations et d'évaluer la sensibilité des indicateurs de volatilité aux observations potentiellement atypiques.

Au-delà de l'analyse statistique, ce travail vise à transformer des données brutes en informations exploitables, tout en documentant les choix méthodologiques et les limites des résultats.

## 2. Objectifs de l'analyse

Les principaux objectifs sont les suivants :

- Étudier l'évolution historique du taux USD/CDF.
- Identifier les périodes de dépréciation et d'appréciation du franc congolais.
- Mesurer les variations quotidiennes, mensuelles et annuelles.
- Analyser les tendances à l'aide de statistiques descriptives et de moyennes mobiles.
- Mesurer la volatilité du taux de change.
- Détecter et examiner les observations potentiellement atypiques.
- Évaluer l'impact de ces observations sur les résultats statistiques.
- Produire des visualisations permettant de communiquer clairement les résultats.

**Convention d'interprétation :** une hausse du taux USD/CDF signifie qu'il faut davantage de francs congolais pour obtenir un dollar. Elle correspond donc à une dépréciation du CDF. À l'inverse, une baisse du taux traduit une appréciation du franc congolais.

## 3. Données utilisées

| Élément | Description |
|---|---|
| Source | Banque Centrale du Congo (BCC) |
| Période | 2 janvier 2017 – 9 décembre 2026 |
| Nombre d'observations | 2 516 |
| Nombre de séries initiales | 21 taux de change |
| Variable étudiée | USD/CDF |
| Fréquence | Observations journalières disponibles |
| Format | CSV |

Le fichier source contient plusieurs séries de taux de change. Le périmètre de cette étude est volontairement limité au taux USD/CDF.

### Préparation des données

Le processus de préparation a notamment porté sur :

- l'examen de la structure et des types de données ;
- la vérification des dates et de leur unicité ;
- le contrôle des valeurs manquantes ;
- la vérification de l'ordre chronologique ;
- l'identification des observations suspectes ;
- la création d'un jeu de données préparé pour l'analyse.

Le fichier brut est conservé sans modification. Les observations suspectes sont signalées à l'aide d'un indicateur (`is_anomaly`) plutôt que supprimées ou corrigées arbitrairement.

Le fichier USD/CDF utilisé pour l'analyse ne présente aucune valeur manquante sur la période étudiée.

## 4. Méthodologie et démarche analytique

Le projet a été réalisé selon une démarche progressive d'analyse de données.

### Étape 1 — Data Profiling & Exploratory Data Analysis

- Exploration du jeu de données.
- Analyse de la structure et des caractéristiques des variables.
- Vérification de la qualité des données.
- Étude des distributions et des statistiques descriptives.
- Première visualisation de l'évolution du taux.

### Étape 2 — Data Cleaning & Preparation

- Contrôle des formats et des dates.
- Vérification des doublons et des valeurs manquantes.
- Signalement des observations potentiellement atypiques.
- Préparation du fichier destiné aux analyses.

### Étape 3 — Financial Data Analysis

- Analyse des variations quotidiennes.
- Étude des évolutions mensuelles et annuelles.
- Calcul des moyennes mobiles sur 30 et 90 observations.
- Classification des périodes d'appréciation, de dépréciation et de stabilité.
- Estimation de la volatilité annualisée.
- Analyse de sensibilité et tests de robustesse.

### Indicateurs utilisés

**Variation en pourcentage**

La variation entre deux observations successives est calculée comme suit :

\[
Variation_t = \left(\frac{Taux_t}{Taux_{t-1}}-1\right)\times 100
\]

**Variation annuelle**

\[
Variation_{annuelle} = \left(\frac{Taux_{final}}{Taux_{initial}}-1\right)\times 100
\]

Les taux initial et final correspondent respectivement à la première et à la dernière cotation disponible de chaque année.

**Volatilité annualisée**

\[
Volatilité = \sigma_{quotidienne}\times\sqrt{252}
\]

Le facteur 252 représente une convention couramment utilisée pour approximer le nombre de jours de cotation sur une année.

La volatilité calculée est un indicateur statistique rétrospectif. Elle ne constitue pas une prévision de l'évolution future du taux de change.

## 5. Principaux résultats

### 5.1 Évolution annuelle du taux USD/CDF

| Année | Variation annuelle |
|---|---:|
| 2017 | +30,96 % |
| 2018 | +2,73 % |
| 2019 | +2,28 % |
| 2020 | +17,86 % |
| 2021 | +1,43 % |
| 2022 | +0,83 % |
| 2023 | +32,86 % |
| 2024 | +6,60 % |
| 2025 | -23,49 % |
| 2026 | +3,57 % |

*Remarque : les années 2017 et 2026 ne couvrent pas une année civile complète.*

Quelques observations ressortent de cette analyse :

- **2017 :** forte hausse du taux USD/CDF.
- **2018–2019 :** progression plus modérée.
- **2020 :** reprise de la dépréciation du franc congolais.
- **2021–2022 :** évolution relativement limitée.
- **2023 :** nouvelle phase de forte dépréciation.
- **2024 :** poursuite de la hausse du taux, à un rythme plus modéré.
- **2025 :** baisse importante du taux, correspondant à une appréciation du franc congolais.
- **2026 :** évolution positive du taux sur la période observée.

La variation de -23,49 % enregistrée en 2025 correspond à une appréciation d'environ 30,7 % du CDF lorsque celle-ci est exprimée comme variation de la valeur du franc congolais en dollars.

### 5.2 Analyse de la volatilité

La volatilité permet d'évaluer l'ampleur des fluctuations du taux de change autour de ses variations habituelles.

Trois scénarios ont été comparés :

- **Scénario A :** aucune exclusion d'observations.
- **Scénario B :** exclusion des transitions affectées par les 14 dates initialement signalées.
- **Scénario C :** scénario B complété par les pics-retours supplémentaires détectés lors du test de robustesse.

| Année | Scénario A | Scénario B | Scénario C |
|---|---:|---:|---:|
| 2017 | 77,38 % | 12,43 % | 12,43 % |
| 2018 | 88,25 % | 0,80 % | 0,80 % |
| 2019 | 18,44 % | 0,91 % | 0,91 % |
| 2020 | 15,88 % | 3,48 % | 3,48 % |
| 2021 | 0,54 % | 0,54 % | 0,54 % |
| 2022 | 0,70 % | 0,70 % | 0,70 % |
| 2023 | 32,66 % | 32,66 % | 18,65 % |
| 2024 | 7,07 % | 7,07 % | 7,07 % |
| 2025 | 14,99 % | 14,99 % | 14,99 % |
| 2026 | 17,13 % | 17,13 % | 17,13 % |

Les résultats montrent que certaines observations atypiques peuvent fortement influencer les estimations de volatilité.

Le cas de 2017 et 2018 illustre particulièrement cette sensibilité. En 2023, l'ajout des pics-retours détectés fait passer la volatilité annualisée de 32,66 % à 18,65 %.

Ces résultats soulignent l'importance de contrôler la qualité des données avant d'interpréter des indicateurs financiers.

### 5.3 Détection complémentaire des pics-retours

Un contrôle complémentaire a été développé pour identifier les mouvements importants suivis d'un mouvement inverse le jour de cotation suivant.

La règle expérimentale retenue détecte :

- une variation absolue supérieure à 5 % ;
- suivie d'un mouvement inverse annulant au moins 70 % de la variation initiale.

Le script a détecté 9 cas, dont 2 déjà signalés et 7 observations supplémentaires en 2023.

Cette règle constitue un outil exploratoire de détection. Ses seuils sont des paramètres de travail et ne représentent pas une norme universelle de détection des anomalies.

Les observations détectées ne sont pas automatiquement considérées comme des erreurs : leur origine doit être vérifiée avant toute correction.

## 6. Visualisations

Les graphiques produits permettent d'examiner différentes dimensions du comportement du taux de change.

Parmi les visualisations disponibles :

- évolution mensuelle du taux USD/CDF ;
- variations mensuelles ;
- amplitude mensuelle des fluctuations ;
- comparaison de la volatilité selon les scénarios de traitement.

**Évolution mensuelle du taux USD/CDF**

![Évolution mensuelle du taux USD/CDF](reports/usd_cdf_monthly_evolution.png)

**Robustesse de la volatilité**

![Comparaison de la volatilité selon les scénarios](reports/usd_cdf_volatility_robustness.png)

Les graphiques complémentaires sont disponibles dans le dossier `reports/`.


## 7. Outils et technologies

| Outil / Technologie | Utilisation |
|---|---|
| Python | Analyse et traitement des données |
| Pandas | Manipulation et préparation des données |
| NumPy | Calculs numériques et statistiques |
| Matplotlib | Visualisation des résultats |
| Jupyter Notebook | Exploration et documentation des analyses |
| VS Code | Environnement de développement |
| Git & GitHub | Gestion de versions et publication du projet |
| uv | Gestion de l'environnement Python |

## 8. Utilisation de l'intelligence artificielle

L'intelligence artificielle a été utilisée comme un outil d'assistance tout au long du projet, notamment pour :

- challenger certains choix méthodologiques ;
- accélérer la recherche de solutions techniques ;
- assister le développement et la vérification de scripts ;
- examiner la cohérence des résultats ;
- améliorer la documentation et la présentation des livrables.

Les outils d'IA ont notamment servi d'assistants techniques et analytiques. Ils n'ont pas remplacé le travail d'exploration, les choix de périmètre, l'interprétation des résultats ni la validation finale.

Les décisions méthodologiques, les contrôles et la responsabilité des résultats présentés relèvent de l'auteur du projet.

L'objectif était d'utiliser l'IA de manière maîtrisée : comme un levier de productivité et de réflexion critique, et non comme un substitut à la compétence analytique.

## 9. Limites de l'étude

Cette analyse comporte plusieurs limites à prendre en compte :

- Elle porte uniquement sur le taux USD/CDF.
- Elle ne prend pas en compte l'inflation, les réserves de change, les interventions monétaires ou le marché parallèle.
- Les interruptions observées dans les dates de cotation ne permettent pas, à elles seules, d'établir leurs causes.
- Les observations suspectes sont signalées, mais leur origine n'est pas systématiquement confirmée.
- Les résultats de volatilité dépendent des règles d'exclusion retenues.
- L'année 2026 est partielle.

Par conséquent, les résultats décrivent le comportement statistique du taux observé. Ils ne permettent pas, à eux seuls, d'établir les causes économiques des fluctuations.


## 10. Structure du projet

```text
01_USD_CDF_ANALYSIS/
│
├── data/
│   └── processed/
│       └── usd_cdf_cleaned.csv
│
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_data_analysis.ipynb
│
├── src/
│   └── robustness_check.py
│
├── reports/
│   ├── usd_cdf_annual_volatility.png
│   ├── usd_cdf_monthly_amplitude.png
│   ├── usd_cdf_monthly_evolution.png
│   ├── usd_cdf_monthly_variations.png
│   ├── usd_cdf_monthly_volatility.png
│   ├── usd_cdf_moving_averages.png
│   ├── usd_cdf_rolling_volatility.png
│   ├── usd_cdf_volatility_robustness.csv
│   └── usd_cdf_volatility_robustness.png
│
├── .gitignore
└── README.md
```

**Note :** le fichier source original (`data/raw/cours-de-change.csv`) est conservé localement et volontairement exclu du dépôt public.


## 11. Reproduire l'analyse

Les commandes suivantes doivent être exécutées depuis le dossier `01_USD_CDF_ANALYSIS/`, avec l'environnement Python du projet activé.

### Installation des dépendances

```bash
uv pip install pandas numpy matplotlib ipykernel
```

### Exécution des notebooks

Exécuter les notebooks dans l'ordre :

1. `01_data_profiling.ipynb`
2. `02_data_cleaning.ipynb`
3. `03_data_analysis.ipynb`

### Exécution du contrôle de robustesse

```bash
python src/robustness_check.py
```

## 12. Conclusion

Ce projet met en pratique une démarche complète d'analyse de données appliquée à une problématique financière réelle : exploration, préparation, analyse statistique, visualisation et contrôle de robustesse.

L'un des principaux enseignements est que la qualité des données conditionne directement la fiabilité des indicateurs produits. Une variation extrême ne doit pas être interprétée automatiquement comme un phénomène économique réel sans examen préalable de sa cohérence.

Ce travail constitue une première application de l'analyse de données financières au contexte congolais et une base pour des études ultérieures intégrant davantage de variables économiques et monétaires.

---

**Auteur :** Daniel TSHIBANGU BUKASA

**Domaine :** Data Analytics | Financial Data Analysis

**Source principale des données :** Banque Centrale du Congo (BCC)

**Période étudiée :** 2017–2026

*Projet réalisé dans le cadre du développement de compétences professionnelles en analyse de données.*
