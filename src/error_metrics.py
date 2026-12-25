"""Metrik kesalahan penargetan bansos: inclusion & exclusion error."""
import numpy as np
import pandas as pd


def confusion_metrics(actual_poor, predicted_poor):
    a = np.asarray(actual_poor).astype(int); p = np.asarray(predicted_poor).astype(int)
    tp = int(((a == 1) & (p == 1)).sum()); fp = int(((a == 0) & (p == 1)).sum())
    tn = int(((a == 0) & (p == 0)).sum()); fn = int(((a == 1) & (p == 0)).sum())
    n = len(a)
    return {"TP": tp, "FP": fp, "TN": tn, "FN": fn,
            "inclusion_error_pct": round(100 * fp / max(fp + tn, 1), 2),   # orang kaya dapat bansos
            "exclusion_error_pct": round(100 * fn / max(fn + tp, 1), 2),   # orang miskin tidak dapat
            "sensitivity_pct": round(100 * tp / max(tp + fn, 1), 2),
            "precision_pct": round(100 * tp / max(tp + fp, 1), 2),
            "accuracy_pct": round(100 * (tp + tn) / n, 2),
            "targeting_accuracy_pct": round(100 * (tp + tn) / n, 2),
            "coverage_of_poor_pct": round(100 * tp / max(tp + fn, 1), 2)}


def metrics_by_group(df, group_col="province", actual="actual_poor", predicted="received_bansos"):
    rows = []
    for g, sub in df.groupby(group_col):
        m = confusion_metrics(sub[actual], sub[predicted])
        rows.append({"group": g, "n": len(sub), "actual_poor_pct": round(100 * sub[actual].mean(), 1), **m})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    a = rng.random(200) < 0.3; p = rng.random(200) < 0.4
    print(confusion_metrics(a, p))
