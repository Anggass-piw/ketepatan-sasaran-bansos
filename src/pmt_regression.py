"""Proxy Means Test (PMT): regresi ridge untuk memprediksi kemiskinan dari proksi kesejahteraan."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
POVERTY_LINE_RP = 550000.0
FEATURES = ["housing_score", "asset_score", "household_size", "education_head", "electricity_access",
            "clean_water_access", "occupation_risk", "dependency_ratio"]


def load_data(path=ROOT / "data/dtks_synthetic.csv"):
    df = pd.read_csv(path)
    df["actual_poor"] = (df["expenditure_per_capita"] < POVERTY_LINE_RP).astype(int)
    df["log_expenditure"] = np.log(df["expenditure_per_capita"])
    return df


def fit_pmt(df=None, seed=42):
    if df is None:
        df = load_data()
    Xtr, Xte, ytr, yte, dtr, dte = train_test_split(df[FEATURES], df["log_expenditure"], df, test_size=0.3, random_state=seed)
    model = Ridge(alpha=1.0).fit(Xtr, ytr)
    pred_log = model.predict(Xte)
    pred_exp = np.exp(pred_log)
    pred_poor = (pred_exp < POVERTY_LINE_RP).astype(int)
    out = df.copy()
    out["pred_expenditure"] = np.exp(model.predict(df[FEATURES]))
    out["pmt_poor"] = (out["pred_expenditure"] < POVERTY_LINE_RP).astype(int)
    coefs = pd.Series(model.coef_, index=FEATURES).sort_values(key=np.abs, ascending=False)
    return {"model": model, "r2_log_expenditure": round(float(r2_score(yte, pred_log)), 3),
            "test_accuracy": round(float((pred_poor == dte["actual_poor"].to_numpy()).mean() * 100), 2),
            "coefs": coefs.round(3), "data": out, "test_data": dte.assign(pmt_poor=pred_poor)}


if __name__ == "__main__":
    res = fit_pmt()
    print("R2 log pengeluaran:", res["r2_log_expenditure"], "| akurasi PMT holdout:", res["test_accuracy"], "%")
    print("koefisien teratas:\n", res["coefs"].head(5).to_string())
