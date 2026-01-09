import io
import os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from config.settings import FICHIER_DAU_MODELE

def generate_dau_pdf(mapping_text: str):
    if not os.path.exists(FICHIER_DAU_MODELE):
        return None

    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica-Bold", 10)
    lines = mapping_text.split('\n')
    for line in lines:
        if ":" in line:
            parts = line.split(':')
            case, val = parts[0].upper(), parts[1].strip()
            if "CASE 1" in case: can.drawString(75, 755, val)
            elif "CASE 2" in case: can.drawString(75, 710, val[:50])
            elif "CASE 8" in case: can.drawString(335, 710, val[:50])
            elif "CASE 15" in case: can.drawString(75, 620, val)
            elif "CASE 31" in case: can.drawString(75, 480, val[:60])
            elif "CASE 33" in case: can.drawString(455, 480, val)
            elif "CASE 38" in case: can.drawString(455, 440, val)
            elif "CASE 47" in case and "TOTAL" in val.upper(): can.drawString(455, 180, val)
    can.save()
    packet.seek(0)

    new_pdf = PdfReader(packet)
    existing_pdf = PdfReader(open(FICHIER_DAU_MODELE, "rb"))
    output = PdfWriter()
    page = existing_pdf.pages[0]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)

    final_buffer = io.BytesIO()
    output.write(final_buffer)
    final_buffer.seek(0)
    return final_buffer
