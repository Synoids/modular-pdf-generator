# Modular PDF Generator

Workspace pembuat PDF lokal berbasis Python dan ReportLab yang modular, reusable, dan nyaman dipakai untuk workflow sehari-hari — terutama workflow yang dibantu AI.

Project ini awalnya lahir dari masalah yang cukup sering terjadi saat menggunakan AI untuk membuat dokumen PDF panjang.

Biasanya AI bisa membantu membuat layout atau script ReportLab, tapi ketika dokumen mulai panjang:

* context/token habis,
* output terpotong,
* syntax rusak,
* atau session chat keburu selesai.

Akhirnya workflow jadi berantakan karena harus copy-paste kode manual dan memperbaiki layout dari awal lagi.

Daripada terus mengulang proses itu, project ini dibuat sebagai reusable local workspace untuk:

* melanjutkan workflow generate PDF,
* memisahkan content dan layout,
* menyimpan reusable template,
* dan membuat AI-assisted PDF generation jadi lebih stabil dan maintainable.

---

# Kenapa Project Ini Dibuat?

Karena AI sebenarnya sangat bagus untuk:

* membuat struktur konten,
* menulis teks,
* membuat data JSON,
* dan menyusun dokumen.

Tapi AI kurang cocok untuk:

* menjaga layout Python panjang,
* mempertahankan struktur ReportLab kompleks,
* atau melanjutkan dokumen besar tanpa kehilangan context.

Jadi pendekatan project ini sederhana:

```text
AI → JSON / Markdown → Reusable PDF Engine → Final PDF
```

AI fokus membuat konten.

Workspace ini fokus menangani:

* rendering,
* layout,
* theme,
* dan reusable architecture.

---

# ✨ Fitur Utama

## JSON-Driven Rendering

Generate dokumen PDF langsung dari file JSON terstruktur.

Cocok untuk workflow AI karena AI jauh lebih stabil menghasilkan JSON dibanding script ReportLab penuh.

```bash
python generate.py json examples/json/sample_report.json --theme corporate
```

---

## Markdown Support

Render file Markdown langsung menjadi PDF.

Support:

* headings,
* lists,
* quote blocks,
* code blocks,
* dan struktur dasar markdown lainnya.

```bash
python generate.py markdown examples/markdown/sample.md --theme minimalist
```

---

## Reusable Theme System

Ganti tampilan dokumen secara instan menggunakan theme bawaan:

* `academic`
* `corporate`
* `minimalist`

Tanpa perlu mengubah layout satu per satu.

---

## Reusable Components

Sudah tersedia berbagai komponen siap pakai seperti:

* cover page,
* callout box,
* quote section,
* divider,
* zebra-striped tables,
* code block,
* dan reusable spacing/layout helpers.

---

## AI-Friendly Workflow

Project ini memang dirancang untuk workflow AI-assisted.

Kalau AI berhenti di tengah proses generate dokumen:

* engine PDF tetap aman,
* layout tidak rusak,
* dan Anda cukup melanjutkan data/content-nya saja.

---

# 📄 Sample Outputs

Beberapa contoh PDF yang digenerate langsung dari workspace ini:

* 📄 Corporate Tech Report
* 📄 Academic Guide
* 📄 JSON Data-Driven Demo
* 📄 Markdown Parser Demo

## Preview

|                        Invoice                        |                        Meeting Notes                        |                        Business Proposal                        |
| :---------------------------------------------------: | :---------------------------------------------------------: | :-------------------------------------------------------------: |
| <img src="examples/invoice/preview.png" width="250"/> | <img src="examples/meeting_notes/preview.png" width="250"/> | <img src="examples/business_proposal/preview.png" width="250"/> |
|                     Invoice Layout                    |                     Meeting Notes Layout                    |                     Business Proposal Layout                    |

---

# 📂 Struktur Project

```text
.
├── ai/                 # Workflow AI, prompts, dan schema JSON
├── assets/             # Font, logo, dan static assets
├── config/             # Konfigurasi global
├── core/               # PDF engine, themes, components, markdown parser
├── data/               # Structured document data
├── examples/           # Contoh JSON, Markdown, dan sample outputs
├── outputs/            # Generated PDFs
├── templates/          # Blueprint/layout dokumen
├── generate.py         # CLI entry point
└── README.md
```

---

# 🚀 Instalasi

```bash
pip install -r requirements.txt
```

---

# 🛠️ Cara Pakai

## Generate dari JSON

Recommended untuk workflow AI.

```bash
python generate.py json examples/json/sample_report.json --theme corporate
```

---

## Generate dari Markdown

```bash
python generate.py markdown examples/markdown/sample.md --theme minimalist
```

---

## Generate dari Custom Template

```bash
python generate.py template tech_report --theme academic --output custom_name.pdf
```

---

# 🤖 Workflow AI yang Direkomendasikan

Kalau menggunakan ChatGPT, Claude, atau Gemini:

## Jangan minta AI membuat full ReportLab code

Untuk dokumen panjang, biasanya:

* code akan terpotong,
* context habis,
* atau syntax rusak.

## Lebih baik:

1. Minta AI membuat JSON sesuai schema.
2. Simpan hasilnya sebagai `.json`.
3. Render menggunakan workspace ini.

Contoh:

```bash
python generate.py json laporan.json
```

Kalau AI berhenti di tengah generation, cukup lanjutkan:

> “continue from the last array item”

Karena yang dilanjutkan hanya data/content, bukan layout engine Python.

---

# 🧩 Menambahkan Komponen Baru

Perlu komponen custom?

Misalnya:

* banner,
* chart,
* custom section,
* atau layout tertentu.

Cukup:

1. Tambahkan helper/component baru di `core/components.py`
2. Mapping component tersebut di `templates/json_document.py`

Tetap simple.
Tidak perlu inheritance kompleks atau architecture enterprise.

---

# Filosofi Project

Project ini bukan:

* enterprise PDF framework,
* visual drag-and-drop builder,
* atau universal document engine.

Fokus project ini adalah:

> lightweight modular PDF workspace untuk practical AI-assisted document generation.

Tetap:

* sederhana,
* reusable,
* maintainable,
* dan nyaman dipakai sehari-hari.
