"""
Tech Report Template builder for the 2026 Showcase.
Tests multiple components, spacing, and long document rendering.
"""
from core.components import create_title, create_heading, create_paragraph, create_bullet_list, create_spacer, create_table
from core.layout import build_document
from core.themes import get_theme_styles
from reportlab.platypus import PageBreak

def build_tech_report(data, output_filename, theme='corporate'):
    styles = get_theme_styles(theme)
    story = []

    # 1. Cover Page
    story.append(create_spacer(8))
    story.append(create_title(data.get('title', 'Laporan Teknologi'), styles))
    story.append(create_spacer(1))
    story.append(create_heading(data.get('subtitle', ''), level=2, styles=styles))
    story.append(create_spacer(12))
    story.append(create_paragraph(data.get('company', ''), styles, is_bold=True))
    story.append(create_paragraph(data.get('year', ''), styles))
    story.append(PageBreak())

    # 2. Table of Contents Dummy
    story.append(create_heading("Daftar Isi", level=1, styles=styles))
    story.append(create_spacer(1))
    for i, toc_item in enumerate(data.get('toc', [])):
        story.append(create_paragraph(f"{i+1}. {toc_item}", styles))
        story.append(create_spacer(0.2))
    story.append(PageBreak())

    # 3. Executive Summary
    story.append(create_heading("Ringkasan Eksekutif", level=1, styles=styles))
    for p in data.get('executive_summary', []):
        story.append(create_paragraph(p, styles))
        story.append(create_spacer(0.3))
    story.append(PageBreak())

    # 4. Pendahuluan
    story.append(create_heading("1. Pendahuluan", level=1, styles=styles))
    for section in data.get('pendahuluan', []):
        story.append(create_heading(section['title'], level=2, styles=styles))
        for p in section['paragraphs']:
            story.append(create_paragraph(p, styles))
            story.append(create_spacer(0.3))
    story.append(PageBreak())

    # 5. Analisis Teknologi
    story.append(create_heading("2. Analisis Teknologi Utama", level=1, styles=styles))
    for tech in data.get('analisis_teknologi', []):
        story.append(create_heading(tech['name'], level=2, styles=styles))
        for p in tech['paragraphs']:
            story.append(create_paragraph(p, styles))
            story.append(create_spacer(0.3))
        if tech.get('bullets'):
            story.append(create_bullet_list(tech['bullets'], styles))
            story.append(create_spacer(0.5))
        
        # Long repetitive paragraphs to test spacing/breaking
        lorem_filler = "Analisis mendalam ini menegaskan bahwa skalabilitas infrastruktur harus berjalan seiring dengan budaya perusahaan yang adaptif. " * 8
        story.append(create_paragraph(lorem_filler, styles))
        story.append(create_spacer(0.5))

    story.append(PageBreak())

    # 6. Tabel Dummy
    story.append(create_heading("3. Tabel Perbandingan dan Metrik", level=1, styles=styles))
    story.append(create_paragraph("Tabel 3.1 - Perbandingan Framework Modern", styles, is_bold=True))
    story.append(create_table(data.get('table_comparison', []), col_widths=[3.5*28.3, 4.5*28.3, 3.5*28.3, 3.5*28.3])) # Convert cm to points approximately if we don't import cm
    story.append(create_spacer(1))
    
    story.append(create_paragraph("Tabel 3.2 - Metrik Keuangan 2026", styles, is_bold=True))
    story.append(create_table(data.get('table_metrics', []), col_widths=[4.5*28.3, 3.5*28.3, 3.5*28.3, 3.5*28.3]))
    story.append(PageBreak())

    # 7. Diagram Placeholder Section
    story.append(create_heading("4. Visualisasi Data (Placeholder)", level=1, styles=styles))
    
    story.append(create_spacer(2))
    story.append(create_paragraph("[ AREA INFOGRAFIS: Roadmap Inovasi 2026-2030 ]", styles, is_bold=True))
    story.append(create_spacer(10))
    
    story.append(create_paragraph("[ AREA CHART: Pertumbuhan Pengguna vs Revenue ]", styles, is_bold=True))
    story.append(create_spacer(10))
    story.append(PageBreak())

    # 8. Studi Kasus
    story.append(create_heading("5. Studi Kasus Implementasi", level=1, styles=styles))
    for case in data.get('studi_kasus', []):
        story.append(create_heading(case['title'], level=2, styles=styles))
        story.append(create_paragraph(case['content'], styles))
        story.append(create_spacer(0.5))
    story.append(PageBreak())

    # 9. Kesimpulan
    story.append(create_heading("6. Kesimpulan dan Rekomendasi", level=1, styles=styles))
    for p in data.get('kesimpulan', []):
        story.append(create_paragraph(p, styles))
        story.append(create_spacer(0.3))
    story.append(PageBreak())

    # 10. Appendix - Forcing multiple pages
    story.append(create_heading("Lampiran (Appendix)", level=1, styles=styles))
    for i in range(12): 
        story.append(create_heading(f"Lampiran A.{i+1} - Data Teknis Tambahan Log Sistem", level=2, styles=styles))
        filler = f"Bagian lampiran ini mensimulasikan hasil dari export data log. Data entry ke-{i+1} menunjukkan performa stabil. " * 25
        story.append(create_paragraph(filler, styles))
        story.append(create_spacer(0.5))
    
    # Adding more pages to ensure it reaches 10-15 pages
    for i in range(15):
        story.append(create_heading(f"Klausul Tambahan Bagian {i+1}", level=2, styles=styles))
        story.append(create_paragraph("Dokumen panjang ini digunakan untuk memverifikasi fungsionalitas page breaking pada arsitektur Modular PDF Generator. Dengan pemisahan layer antara data dan presentasi, modifikasi panjang halaman seperti ini sama sekali tidak mengganggu struktur inti aplikasi. " * 30, styles))
        story.append(create_spacer(0.5))

    header_text = data.get('header', 'Laporan Teknologi 2026')
    footer_text = data.get('footer', 'Nusantara Digital Innovations')

    return build_document(output_filename, story, header_text=header_text, footer_text=footer_text)
