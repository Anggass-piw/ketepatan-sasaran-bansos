# ketepatan-sasaran-bansos

Audit ketepatan sasaran bansos: metrik inclusion/exclusion error, model Proxy Means Test (ridge regression), dan dashboard Plotly perbandingan penerima saat ini vs PMT.

## Struktur Proyek

```
ketepatan-sasaran-bansos/
├── .gitignore
├── requirements.txt
├── data/
│   ├── dtks_synthetic.csv
├── src/
│   ├── audit_dashboard.py
│   ├── error_metrics.py
│   ├── pmt_regression.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/error_metrics.py
python src/pmt_regression.py
python src/audit_dashboard.py
```

Dashboard tersimpan di `audit_bansos.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
