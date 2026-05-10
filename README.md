# Modular PDF Generator

Workspace generator PDF modular berbasis Python dan ReportLab untuk membantu pembuatan berbagai dokumen secara reusable, rapi, dan mudah dikembangkan.

Project ini dibuat dari kebutuhan sederhana tetapi sangat sering terjadi saat menggunakan AI untuk membuat dokumen PDF.

Kadang model AI sudah berhasil membuat struktur atau script PDF menggunakan ReportLab, tetapi prosesnya berhenti karena limit token atau session habis sebelum dokumen selesai dibuat. Akhirnya script harus dicopy manual lalu dilanjutkan sendiri atau menggunakan model AI lain.

Daripada terus membuat script PDF baru dari awal setiap kali membuat dokumen, project ini dibuat sebagai reusable local workspace untuk melanjutkan, mengelola, dan menghasilkan PDF dengan workflow yang lebih praktis.

---

# 🎯 Tujuan Project

Project ini bertujuan untuk:

* mempercepat proses pembuatan PDF,
* mengurangi penulisan layout berulang,
* memisahkan struktur dokumen dengan isi konten,
* mempermudah workflow AI-assisted PDF generation,
* dan menyediakan reusable PDF architecture untuk berbagai kebutuhan dokumen.

Workspace ini bukan framework enterprise besar.

Fokus utama project:

* sederhana,
* modular,
* reusable,
* dan nyaman digunakan untuk workflow sehari-hari.

---

# ✨ Latar Belakang

Project ini muncul karena workflow seperti berikut:

1. Membuat dokumen PDF menggunakan AI
2. AI menghasilkan script ReportLab
3. Session/token AI habis sebelum selesai
4. Script dicopy manual
5. Dilanjutkan menggunakan model AI lain atau dikerjakan sendiri
6. Mengulang struktur PDF yang sama berkali-kali

Karena proses tersebut cukup repetitif, akhirnya dibuat reusable workspace ini agar:

* struktur PDF tidak perlu ditulis ulang,
* styling bisa digunakan kembali,
* template dapat dipakai berkali-kali,
* dan proses generate PDF menjadi lebih efisien.

---

# 📂 Struktur Project

```text
.
├── assets/         # Font, logo, dan file statis
├── config/         # Konfigurasi global
├── core/           # Reusable component, layout, dan styling
├── data/           # Isi dokumen (JSON/dictionary/data)
├── outputs/        # Hasil file PDF
├── templates/      # Template dokumen
├── generate.py     # Entry point generator
└── README.md
```

---

# 🚀 Instalasi

Install dependency menggunakan:

```bash
pip install -r requirements.txt
```

Atau install ReportLab secara langsung:

```bash
pip install reportlab
```

---

# 🛠️ Cara Menggunakan

Generate dokumen menggunakan command sederhana:

```bash
python generate.py guide_document
```

Hasil PDF akan otomatis masuk ke folder:

```text
outputs/
```

---

# 🧩 Membuat Template Baru

1. Buat file baru di folder `templates/`
2. Gunakan reusable component dari `core/components.py`
3. Susun struktur dokumen
4. Daftarkan template di `generate.py`
5. Generate PDF menggunakan CLI

Contoh:

```bash
python generate.py business_report
```

---

# ⭐ Filosofi Project

Project ini sengaja dibuat:

* tidak terlalu kompleks,
* tidak terlalu enterprise,
* dan tidak terlalu banyak abstraction.

Fokus utama:

* readability,
* reusability,
* maintainability,
* dan developer experience.

Pendekatan functional lebih diprioritaskan dibanding class architecture yang berlebihan.

---

# 📌 Best Practices

* Pisahkan konten dan layout
* Hindari hardcoded long text di template
* Gunakan reusable component
* Buat template tetap sederhana dan mudah dibaca
* Gunakan data terstruktur jika memungkinkan

---

# 📄 Use Cases

Workspace ini cocok digunakan untuk:

* artikel akademik,
* laporan bisnis,
* proposal,
* dokumentasi project,
* panduan,
* AI-assisted PDF workflow,
* dan berbagai kebutuhan generate PDF lainnya.

---

# 🤖 Workflow dengan AI

Salah satu workflow utama project ini:

1. Generate struktur dokumen menggunakan AI
2. Jika AI limit/session habis, lanjutkan secara lokal
3. Reuse struktur dan component yang sudah ada
4. Generate PDF langsung menggunakan ReportLab

Dengan workflow ini, proses pembuatan dokumen menjadi:

* lebih cepat,
* lebih reusable,
* dan tidak repetitif.

---

# 📦 Rencana Pengembangan

Beberapa ide pengembangan berikutnya:

* theme system,
* markdown to PDF,
* dynamic table generator,
* image helper,
* chart helper,
* JSON-driven document rendering,
* template registry system,
* dan asset management yang lebih baik.

---

# English Summary

Modular PDF Generator is a reusable local PDF generation workspace built with Python and ReportLab.

This project was created to simplify AI-assisted PDF workflows, especially when AI sessions stop because of token or usage limits before the PDF is finished.

Instead of rewriting PDF layouts repeatedly, this workspace provides:

* reusable templates,
* reusable components,
* modular architecture,
* and a cleaner local PDF generation workflow.

The main focus is practicality, simplicity, and reusability rather than building a large enterprise framework.
