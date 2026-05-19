"""Analyse simple de données menstruelles fictives/locales."""

from __future__ import annotations

import pandas as pd


def load_data(path: str = "data/cycle_data.csv") -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    return df.sort_values(["user_id", "date"])


def wellbeing_priority_score(df: pd.DataFrame) -> pd.DataFrame:
    """Ajoute un score non médical de priorité bien-être de 0 à 100.

    Plus le score est élevé, plus la journée mérite attention, repos ou soutien.
    """
    out = df.copy()
    flow_map = {"light": 10, "medium": 20, "heavy": 30}
    out["flow_score"] = out["flow_level"].map(flow_map).fillna(10)
    out["pain_score"] = out["pain_level"] * 6
    out["stress_score"] = out["stress_level"] * 3
    out["sleep_score"] = (8 - out["sleep_hours"]).clip(lower=0) * 4
    out["cycle_irregularity_score"] = out["cycle_length"].apply(
        lambda x: 20 if x < 21 or x > 35 else 0
    )
    out["wellbeing_priority_score"] = (
        out["flow_score"]
        + out["pain_score"]
        + out["stress_score"]
        + out["sleep_score"]
        + out["cycle_irregularity_score"]
    ).clip(0, 100).round(1)
    return out.drop(columns=["flow_score", "pain_score", "stress_score", "sleep_score", "cycle_irregularity_score"])


def summarize_user(df: pd.DataFrame, user_id: str) -> dict:
    user_df = df[df["user_id"] == user_id]
    if user_df.empty:
        return {"error": "Aucune donnée pour cet identifiant."}

    return {
        "user_id": user_id,
        "nb_entries": int(len(user_df)),
        "cycle_length_mean": round(float(user_df["cycle_length"].mean()), 1),
        "pain_mean": round(float(user_df["pain_level"].mean()), 1),
        "stress_mean": round(float(user_df["stress_level"].mean()), 1),
        "sleep_mean": round(float(user_df["sleep_hours"].mean()), 1),
        "max_priority_score": round(float(user_df["wellbeing_priority_score"].max()), 1),
    }


def attention_flags(row: pd.Series) -> list[str]:
    flags = []
    if row["pain_level"] >= 8:
        flags.append("douleur très élevée")
    if row["flow_level"] == "heavy" and row["pain_level"] >= 7:
        flags.append("flux abondant avec douleur importante")
    if row["cycle_length"] < 21 or row["cycle_length"] > 35:
        flags.append("cycle très court ou très long")
    if row["sleep_hours"] < 5.5 and row["stress_level"] >= 7:
        flags.append("fatigue + stress élevés")
    return flags
