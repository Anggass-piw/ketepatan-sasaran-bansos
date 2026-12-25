"""Dashboard audit ketepatan sasaran bansos: PMT vs data penerima, error per provinsi."""
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pmt_regression import load_data, fit_pmt
from error_metrics import confusion_metrics, metrics_by_group

ROOT = Path(__file__).resolve().parents[1]


def build_dashboard(out=ROOT / "audit_bansos.html"):
    res = fit_pmt()
    df = res["data"]
    pmt = confusion_metrics(df["actual_poor"], df["pmt_poor"])
    existing = confusion_metrics(df["actual_poor"], df["received_bansos"])
    by_prov = metrics_by_group(df, "province", "actual_poor", "received_bansos")
    by_prov_pmt = metrics_by_group(df, "province", "actual_poor", "pmt_poor")
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Error penargetan: PMT vs penerima saat ini",
                                                        "Exclusion error per provinsi"),
                        specs=[[{"type": "xy"}, {"type": "xy"}]])
    labels = ["Inclusion error (%)", "Exclusion error (%)", "Akurasi (%)"]
    fig.add_trace(go.Bar(name="Penerima saat ini", x=labels,
                         y=[existing["inclusion_error_pct"], existing["exclusion_error_pct"], existing["accuracy_pct"]],
                         marker_color="#c62828"), row=1, col=1)
    fig.add_trace(go.Bar(name="Model PMT", x=labels,
                         y=[pmt["inclusion_error_pct"], pmt["exclusion_error_pct"], pmt["accuracy_pct"]],
                         marker_color="#1565c0"), row=1, col=1)
    b = by_prov.sort_values("exclusion_error_pct", ascending=False)
    fig.add_trace(go.Bar(x=b["group"], y=b["exclusion_error_pct"], marker_color="#ef6c00", name="Exclusion saat ini"), row=1, col=2)
    fig.add_trace(go.Scatter(x=by_prov_pmt["group"], y=by_prov_pmt["exclusion_error_pct"], mode="markers",
                             marker=dict(color="#1565c0", size=9), name="Exclusion PMT"), row=1, col=2)
    fig.update_layout(title="Audit Ketepatan Sasaran Bansos (DTKS Sintetis)", height=540, template="plotly_white", barmode="group")
    fig.write_html(out, include_plotlyjs="cdn")
    return out, {"pmt": pmt, "existing": existing, "by_province": by_prov, "by_province_pmt": by_prov_pmt, "r2": res["r2_log_expenditure"]}


if __name__ == "__main__":
    out, info = build_dashboard()
    print("Penerima saat ini - inclusion: %.1f%%, exclusion: %.1f%%, akurasi: %.1f%%" % (
        info["existing"]["inclusion_error_pct"], info["existing"]["exclusion_error_pct"], info["existing"]["accuracy_pct"]))
    print("PMT              - inclusion: %.1f%%, exclusion: %.1f%%, akurasi: %.1f%% (R2=%.2f)" % (
        info["pmt"]["inclusion_error_pct"], info["pmt"]["exclusion_error_pct"], info["pmt"]["accuracy_pct"], info["r2"]))
    print("dashboard:", out)
