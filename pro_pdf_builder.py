# -*- coding: utf-8 -*-
"""
Generate professional, publication-quality textbook-standard examination PDFs
using ReportLab and vector-rendered High-Res Schematics.
"""
import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable, Image
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#1E3A8A"))
            self.drawString(38, 11 * 72 - 28, "JNTUGV (R23) B.TECH IV-I (ECE) | OFFICIAL QUESTION BANK & EXAM SOLUTIONS")
            self.drawRightString(8.5 * 72 - 38, 11 * 72 - 28, "FACULTY COURSE MASTER")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.7)
            self.line(38, 11 * 72 - 32, 8.5 * 72 - 38, 11 * 72 - 32)
        
        # Footer
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.7)
        self.line(38, 36, 8.5 * 72 - 38, 36)
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#475569"))
        self.drawString(38, 24, "Designed for JNTU-GV Affiliated Colleges | Strictly Verified Against Recommended Textbook Blueprints")
        self.drawRightString(8.5 * 72 - 38, 24, f"Page {self._pageNumber} of {page_count}")
        self.restoreState()

def build_pro_subject_pdf(filepath, subject_title, course_code, units_data):
    doc = SimpleDocTemplate(
        filepath,
        pagesize=letter,
        leftMargin=38,
        rightMargin=38,
        topMargin=40,
        bottomMargin=44
    )
    
    styles = getSampleStyleSheet()
    
    title_univ = ParagraphStyle('Univ', parent=styles['Normal'], fontSize=10, leading=13, fontName='Helvetica-Bold', textColor=colors.HexColor('#1E3A8A'), alignment=1)
    title_sub = ParagraphStyle('Subj', parent=styles['Normal'], fontSize=14.5, leading=18, fontName='Helvetica-Bold', textColor=colors.HexColor('#0F172A'), alignment=1, spaceAfter=2)
    meta_sub = ParagraphStyle('Meta', parent=styles['Normal'], fontSize=8.5, leading=12, textColor=colors.HexColor('#475569'), alignment=1)
    
    unit_head = ParagraphStyle('UH', parent=styles['Normal'], fontSize=11, leading=14, fontName='Helvetica-Bold', textColor=colors.white)
    syl_box = ParagraphStyle('SB', parent=styles['Normal'], fontSize=8, leading=11, textColor=colors.HexColor('#334155'))
    
    sec_head = ParagraphStyle('SH', parent=styles['Normal'], fontSize=10, leading=13, fontName='Helvetica-Bold', textColor=colors.HexColor('#1E3A8A'), spaceBefore=6, spaceAfter=3)
    
    q2_text = ParagraphStyle('Q2', parent=styles['Normal'], fontSize=8.8, leading=12, fontName='Helvetica-Bold', textColor=colors.HexColor('#991B1B'))
    ans2_text = ParagraphStyle('A2', parent=styles['Normal'], fontSize=8.3, leading=11.5, textColor=colors.HexColor('#1E293B'))
    
    q5_text = ParagraphStyle('Q5', parent=styles['Normal'], fontSize=9.5, leading=13, fontName='Helvetica-Bold', textColor=colors.HexColor('#831843'))
    body5_text = ParagraphStyle('B5', parent=styles['Normal'], fontSize=8.2, leading=11.3, textColor=colors.HexColor('#1E293B'))
    fig_caption = ParagraphStyle('FC', parent=styles['Normal'], fontSize=7.8, leading=10, fontName='Helvetica-Bold', textColor=colors.HexColor('#0F766E'), alignment=1)

    story = []
    
    # Title Block
    story.append(Paragraph("JAWAHARLAL NEHRU TECHNOLOGICAL UNIVERSITY - GURAJADA - VIZIANAGARAM (JNTU-GV)", title_univ))
    story.append(Spacer(1, 2))
    story.append(Paragraph(f"B.TECH IV YEAR I SEMESTER (ECE - R23) | COMPLETE EXAMINATION GUIDE", ParagraphStyle('BTech', parent=title_univ, fontSize=11, leading=14, textColor=colors.HexColor('#2563EB'))))
    story.append(Paragraph(f"{subject_title.upper()} [COURSE CODE: {course_code}]", title_sub))
    story.append(Paragraph("Chief Examiner Standard: 2-Mark High-Yielding Answers & 5-Mark Comprehensive Model Solutions with Professional Textbook Schematics", meta_sub))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1E3A8A'), spaceBefore=2, spaceAfter=8))
    
    for u in units_data:
        # Unit Header Banner
        header_table = Table([[Paragraph(f"<b>{u['unit_title']}</b>", unit_head)]], colWidths=[536])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1E3A8A')),
            ('PADDING', (0,0), (-1,-1), 4),
            ('ALIGN', (0,0), (-1,-1), 'LEFT'),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 3))
        
        # Syllabus summary box
        syl_tbl = Table([[Paragraph(f"<b>Key Syllabus Topics:</b> {u['syllabus']}", syl_box)]], colWidths=[536])
        syl_tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(syl_tbl)
        story.append(Spacer(1, 5))
        
        # 2-Marks Section
        story.append(Paragraph("PART A: 2-MARK QUESTIONS & PRECISE MODEL ANSWERS", sec_head))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor('#93C5FD'), spaceBefore=1, spaceAfter=4))
        
        for q in u['two_markers']:
            q_flow = Paragraph(f"<b>Q: {q['q']}</b>", q2_text)
            ans_flow = Paragraph(f"<b>Ans:</b> {q['ans']}", ans2_text)
            t = Table([[q_flow], [ans_flow]], colWidths=[536])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FAFAFA')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
                ('PADDING', (0,0), (-1,-1), 3.5),
            ]))
            story.append(t)
            story.append(Spacer(1, 3))
            
        story.append(Spacer(1, 4))
        
        # 5-Marks Section
        story.append(Paragraph("PART B: 5-MARK LONG QUESTIONS & COMPLETE ACCURATE SOLUTIONS", sec_head))
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor('#F472B6'), spaceBefore=1, spaceAfter=4))
        
        for q in u['five_markers']:
            flowables = [
                Paragraph(f"<b>Q: {q['q']}</b>", q5_text),
                Spacer(1, 2)
            ]
            for sec in q['sections']:
                flowables.append(Paragraph(f"<b>{sec['heading']}:</b> {sec['text']}", body5_text))
                
                # Check for professional image file
                if 'image_file' in sec and sec['image_file'] and os.path.exists(sec['image_file']):
                    img_w = sec.get('img_w', 420)
                    img_h = sec.get('img_h', 160)
                    img = Image(sec['image_file'], width=img_w, height=img_h)
                    cap = Paragraph(f"<b>Figure:</b> {sec.get('caption', 'Textbook Schematic Diagram')}", fig_caption)
                    
                    img_tbl = Table([[img], [cap]], colWidths=[526])
                    img_tbl.setStyle(TableStyle([
                        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
                        ('BOX', (0,0), (-1,-1), 0.6, colors.HexColor('#CBD5E1')),
                        ('PADDING', (0,0), (-1,-1), 3),
                        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                    ]))
                    flowables.append(Spacer(1, 2))
                    flowables.append(img_tbl)
                    flowables.append(Spacer(1, 2))
                
                flowables.append(Spacer(1, 2))
            
            box_tbl = Table([[f] for f in flowables], colWidths=[536])
            box_tbl.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.white),
                ('BOX', (0,0), (-1,-1), 0.8, colors.HexColor('#3B82F6')),
                ('LINEBELOW', (0,0), (-1,0), 0.5, colors.HexColor('#BFDBFE')),
                ('PADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(box_tbl)
            story.append(Spacer(1, 5))
            
        story.append(Spacer(1, 8))
        
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[OK] Re-designed Professional PDF: {filepath}")

if __name__ == "__main__":
    print("PDF Pro Engine script ready.")
