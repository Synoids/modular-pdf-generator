"""
Document Layout and Template Boilerplate
Manages headers, footers, and page breaks.
"""
from reportlab.platypus import SimpleDocTemplate
from config.settings import PAGE_SIZE, MARGIN_LEFT, MARGIN_RIGHT, MARGIN_TOP, MARGIN_BOTTOM

def build_document(filename, story, header_text="", footer_text=""):
    """
    Core function to build the PDF document using ReportLab's SimpleDocTemplate.
    """
    doc = SimpleDocTemplate(
        filename,
        pagesize=PAGE_SIZE,
        rightMargin=MARGIN_RIGHT,
        leftMargin=MARGIN_LEFT,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM
    )

    def _header_footer_canvas(canvas, doc):
        canvas.saveState()
        canvas.setFont('Helvetica', 9)
        canvas.setFillColor('#666666')
        
        # Header
        if header_text:
            canvas.drawString(MARGIN_LEFT, PAGE_SIZE[1] - (MARGIN_TOP / 1.5), header_text)
            
        # Footer
        page_num = f"- {doc.page} -"
        canvas.drawCentredString(PAGE_SIZE[0] / 2.0, MARGIN_BOTTOM / 1.5, page_num)
        
        if footer_text:
            canvas.drawRightString(PAGE_SIZE[0] - MARGIN_RIGHT, MARGIN_BOTTOM / 1.5, footer_text)
            
        canvas.restoreState()

    doc.build(story, onFirstPage=_header_footer_canvas, onLaterPages=_header_footer_canvas)
    return filename
