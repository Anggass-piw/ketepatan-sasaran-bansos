# ketepatan-sasaran-bansos

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Tata%20Kelola%20%26%20Sosial-06B6D4?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Audit ketepatan sasaran bansos: metrik inclusion/exclusion error, model Proxy Means Test (ridge regression), dan dashboard Plotly perbandingan penerima saat ini vs PMT.

![Preview ketepatan-sasaran-bansos](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
