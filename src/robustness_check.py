"""
Test de robustesse de la volatilité annuelle USD/CDF.

Question : la volatilité de 2023 (32,66 %) vient-elle du marché, ou de
valeurs isolées qui montent puis redescendent le lendemain (probables
erreurs de saisie / de publication) et que la liste manuelle de 14 dates
ne couvre pas ?

Trois mesures de la volatilité annualisée sont comparées :
  A. toutes les variations quotidiennes (aucune exclusion) ;
  B. méthode du notebook 03 : on exclut les variations qui touchent
     une des 14 dates signalées (is_anomaly) ;
  C. B + exclusion des "pics suivis d'un retour" détectés par une règle
     (voir detecter_pics_retours).

Lancer depuis la racine du projet :
    python src/robustness_check.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parents[1]
CSV = RACINE / "data" / "processed" / "usd_cdf_cleaned.csv"
SORTIE = RACINE / "reports"

SEUIL_PIC = 5.0        # une variation de plus de 5 % (en valeur absolue)...
SEUIL_RETOUR = 0.7     # ...annulée le lendemain à au moins 70 % de son ampleur
JOURS_OUVRES = 252     # facteur d'annualisation, comme dans le notebook 03


def detecter_pics_retours(df: pd.DataFrame) -> pd.Series:
    """Vrai à la date t si la variation du jour est un pic annulé le lendemain."""
    r, r_suivant = df["var_pct"], df["var_pct"].shift(-1)
    pic = r.abs() > SEUIL_PIC
    retour = (r * r_suivant < 0) & (r_suivant.abs() >= SEUIL_RETOUR * r.abs())
    return pic & retour


def volatilite_annualisee(df: pd.DataFrame, exclure: pd.Series | None) -> pd.Series:
    """Écart-type annuel des variations quotidiennes (en %) x racine de 252."""
    d = df[df["var_pct"].notna()]
    if exclure is not None:
        d = d[~exclure.loc[d.index]]
    return d.groupby(d["Date"].dt.year)["var_pct"].std() * np.sqrt(JOURS_OUVRES)


def main() -> None:
    df = pd.read_csv(CSV, parse_dates=["Date"])[["Date", "USD/CDF", "is_anomaly"]]
    df["var_pct"] = df["USD/CDF"].pct_change() * 100

    # Variations touchant une date signalée (méthode actuelle du notebook 03)
    touche_signalee = df["is_anomaly"] | df["is_anomaly"].shift(1, fill_value=False)

    # Variations touchant un pic-retour détecté (jour du pic ET jour du retour)
    pic = detecter_pics_retours(df)
    touche_pic = pic | pic.shift(1, fill_value=False)

    resultat = pd.DataFrame({
        "A_sans_exclusion": volatilite_annualisee(df, None),
        "B_dates_signalees": volatilite_annualisee(df, touche_signalee),
        "C_signalees_et_pics_retours": volatilite_annualisee(
            df, touche_signalee | touche_pic
        ),
    }).round(2)

    detectes = df.loc[pic, ["Date", "USD/CDF", "var_pct", "is_anomaly"]].copy()
    detectes["var_lendemain_pct"] = df["var_pct"].shift(-1)[pic]
    detectes["Date"] = detectes["Date"].dt.date
    print(f"Pics-retours détectés : {len(detectes)} "
          f"(dont {int((~detectes['is_anomaly']).sum())} non signalés)\n")
    print(detectes.round(2).to_string(index=False))
    print("\nVolatilité annualisée (%) :\n")
    print(resultat.to_string())

    SORTIE.mkdir(exist_ok=True)
    resultat.to_csv(SORTIE / "usd_cdf_volatility_robustness.csv")

    ax = resultat.plot.bar(figsize=(13, 5.5), width=0.8)
    ax.set_title("Volatilité annualisée du USD/CDF selon la règle d'exclusion")
    ax.set_xlabel("Année")
    ax.set_ylabel("Volatilité annualisée (%)")
    ax.legend(["A. Aucune exclusion", "B. 14 dates signalées (notebook 03)",
               "C. B + pics suivis d'un retour"])
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(SORTIE / "usd_cdf_volatility_robustness.png", dpi=150)


if __name__ == "__main__":
    main()
