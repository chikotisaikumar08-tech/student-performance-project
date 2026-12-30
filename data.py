"""Data generation and validation for the synthetic student project."""

import numpy as np
import pandas as pd

SEED = 42
ACADEMIC = [
    "student_id", "name", "attendance_pct", "internal1", "internal2",
    "assignment", "lab", "study_hours", "cgpa", "target_final_score",
]
DASHBOARD = [
    "dropped_out", "family_income", "sleep_quality", "stress", "anxiety",
    "self_confidence", "motivation", "social_support",
]
RANGES = {
    "attendance_pct": (0, 100), "internal1": (0, 100), "internal2": (0, 100),
    "assignment": (0, 100), "lab": (0, 100), "study_hours": (0, 24),
    "cgpa": (0, 10), "target_final_score": (0, 100),
    "dropped_out": (0, 1), "family_income": (0, 1000000),
    "sleep_quality": (0, 10), "stress": (0, 1), "anxiety": (0, 1),
    "self_confidence": (0, 1), "motivation": (0, 1), "social_support": (0, 1),
}


def generate_data(n=200, seed=SEED):
    """Generate 200 realistic, reproducible synthetic students."""
    rng = np.random.default_rng(seed)
    attendance = np.clip(rng.normal(78, 15, n), 35, 100)
    study = np.clip(rng.normal(5, 2, n), 0.5, 12)
    marks = np.clip(rng.normal(68, 14, (n, 4)), 20, 100)
    final = np.clip(0.18 * marks[:, 0] + 0.18 * marks[:, 1] +
                    0.17 * marks[:, 2] + 0.17 * marks[:, 3] +
                    0.15 * attendance + 1.1 * study + rng.normal(0, 5, n), 0, 100)
    cgpa = np.clip(final / 10 + rng.normal(0, 0.35, n), 0, 10)
    dropout_prob = np.clip(0.35 - 0.003 * attendance - 0.08 * cgpa + 0.12 * (cgpa < 5), 0.02, 0.75)
    dropped = rng.binomial(1, dropout_prob)
    mental = rng.beta(2, 3, (n, 5))
    mental[:, 2:] = 1 - mental[:, 2:]
    names = [f"Student {i:03d}" for i in range(1, n + 1)]
    df = pd.DataFrame({
        "student_id": np.arange(1001, 1001 + n), "name": names,
        "attendance_pct": attendance, "internal1": marks[:, 0],
        "internal2": marks[:, 1], "assignment": marks[:, 2], "lab": marks[:, 3],
        "study_hours": study, "cgpa": cgpa, "target_final_score": final,
        "dropped_out": dropped, "family_income": rng.integers(80000, 900000, n),
        "sleep_quality": rng.integers(3, 11, n),
        "stress": mental[:, 0], "anxiety": mental[:, 1],
        "self_confidence": mental[:, 2], "motivation": mental[:, 3],
        "social_support": mental[:, 4],
    })
    df[["internal1", "internal2", "assignment", "lab", "target_final_score"]] = (
        df[["internal1", "internal2", "assignment", "lab", "target_final_score"]].round(1)
    )
    df["cgpa"] = df["cgpa"].round(2)
    return df


def validate_data(df):
    """Validate required fields and return a friendly error or None."""
    missing = [c for c in ACADEMIC if c not in df.columns]
    if missing:
        return "Missing required columns: " + ", ".join(missing)
    if len(df) < 10:
        return "Please provide at least 10 rows."
    if df["student_id"].duplicated().any():
        return "Duplicate student_id values are not allowed."
    if df[ACADEMIC].isna().any().any():
        return "Required fields cannot contain missing values."
    for col in ACADEMIC:
        if col not in ("name",):
            try:
                pd.to_numeric(df[col], errors="raise")
            except (TypeError, ValueError):
                return f"Text is not allowed in numeric column: {col}"
    for col in ACADEMIC:
        if col in RANGES:
            lo, hi = RANGES[col]
            vals = pd.to_numeric(df[col])
            if ((vals < lo) | (vals > hi)).any():
                return f"{col} must be between {lo} and {hi}."
    constant = [c for c in ACADEMIC if c not in ("name",) and pd.to_numeric(df[c]).nunique() <= 1]
    if constant:
        return "Constant columns are not useful for modelling: " + ", ".join(constant)
    return None


def load_csv(upload):
    """Read an uploaded CSV and validate it."""
    try:
        df = pd.read_csv(upload)
    except pd.errors.EmptyDataError:
        raise ValueError("The uploaded CSV is empty.")
    except Exception:
        raise ValueError("The uploaded file could not be read as a CSV.")
    error = validate_data(df)
    if error:
        raise ValueError(error)
    return df


def append_manual(df, row):
    """Append and validate one manually entered student."""
    new_df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    error = validate_data(new_df)
    if error:
        raise ValueError(error)
    return new_df

