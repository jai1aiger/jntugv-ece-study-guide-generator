import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
)

def create_subject_qb_pdf(filename, subject_title, course_code, units_data):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#1B365D'),
        alignment=1,
        spaceAfter=4
    )
    
    sub_title_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#4B6B94'),
        alignment=1,
        spaceAfter=12
    )
    
    unit_header_style = ParagraphStyle(
        'UnitHeader',
        parent=styles['Heading2'],
        fontSize=13,
        leading=16,
        textColor=colors.white,
        spaceBefore=0,
        spaceAfter=0
    )
    
    section_sub_style = ParagraphStyle(
        'SectionSub',
        parent=styles['Heading3'],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#004080'),
        spaceBefore=8,
        spaceAfter=4
    )
    
    q_title_style = ParagraphStyle(
        'QTitle',
        parent=styles['Normal'],
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor('#990000'),
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'QBody',
        parent=styles['Normal'],
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#222222')
    )
    
    diagram_box_style = ParagraphStyle(
        'DiagramBox',
        parent=styles['Code'],
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor('#113311'),
        backColor=colors.HexColor('#F4FBF4'),
        borderColor=colors.HexColor('#A3C9A8'),
        borderWidth=0.5,
        borderPadding=4,
        spaceBefore=3,
        spaceAfter=3
    )

    story = []
    
    # Title Banner
    story.append(Paragraph(f"<b>JAWAHARLAL NEHRU TECHNOLOGICAL UNIVERSITY GURAJADA VIZIANAGARAM (JNTU-GV)</b>", ParagraphStyle('Univ', parent=title_style, fontSize=11, leading=14, textColor=colors.HexColor('#555555'))))
    story.append(Spacer(1, 3))
    story.append(Paragraph(f"<b>B.Tech IV-I (ECE) R23 | QUESTION BANK & DETAILED EXAM GUIDE</b>", ParagraphStyle('Branch', parent=title_style, fontSize=13, leading=16, textColor=colors.HexColor('#1B365D'))))
    story.append(Paragraph(f"<b>COURSE: {subject_title.upper()} ({course_code})</b>", ParagraphStyle('Course', parent=title_style, fontSize=12, leading=15, textColor=colors.HexColor('#006699'))))
    story.append(Paragraph("<i>Prepared strictly as per JNTU-GV Examination Blueprint: 2-Mark Precise Answers & Full 5-Mark Comprehensive Answers with ASCII Architecture Diagrams & Mark-Yielding Headings</i>", sub_title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#1B365D'), spaceBefore=2, spaceAfter=8))
    
    for u_idx, unit in enumerate(units_data):
        # Unit banner table
        unit_banner = Table(
            [[Paragraph(f"<b>{unit['unit_title']}</b>", unit_header_style)]],
            colWidths=[540],
            style=TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1B365D')),
                ('PADDING', (0,0), (-1,-1), 5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 5),
            ])
        )
        story.append(unit_banner)
        story.append(Spacer(1, 4))
        
        # Syllabus preview
        story.append(Paragraph(f"<b>Syllabus Coverage:</b> <font color='#444444'>{unit['syllabus']}</font>", ParagraphStyle('Syl', parent=body_style, fontSize=8, leading=10)))
        story.append(Spacer(1, 4))
        
        # 2 Mark Section
        story.append(Paragraph("<b>PART A: 2-MARK HIGH-FREQUENCY QUESTIONS & ACCURATE ANSWERS</b>", section_sub_style))
        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#B0C4DE'), spaceBefore=1, spaceAfter=4))
        
        for q in unit['two_markers']:
            q_p = Paragraph(f"<b>Q: {q['q']}</b>", q_title_style)
            ans_p = Paragraph(f"<b>Ans:</b> {q['ans']}", body_style)
            tbl = Table([[q_p], [ans_p]], colWidths=[540])
            tbl.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#D1D5DB')),
                ('PADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(tbl)
            story.append(Spacer(1, 3))
            
        story.append(Spacer(1, 4))
        # 5 Mark Section
        story.append(Paragraph("<b>PART B: 5-MARK LONG-ANSWER QUESTIONS & FULL MARK-MAXIMIZING SOLUTIONS</b>", section_sub_style))
        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#B0C4DE'), spaceBefore=1, spaceAfter=4))
        
        for q in unit['five_markers']:
            q_p = Paragraph(f"<b>Q: {q['q']}</b>", ParagraphStyle('Q5', parent=q_title_style, fontSize=10, leading=13, textColor=colors.HexColor('#7F1D1D')))
            
            content_cells = [q_p]
            for sec in q['sections']:
                content_cells.append(Paragraph(f"<b>▶ {sec['heading']}:</b> {sec['text']}", body_style))
                if 'diagram' in sec and sec['diagram']:
                    content_cells.append(Paragraph(f"<pre>{sec['diagram']}</pre>", diagram_box_style))
            
            # Pack into a container table or flowables
            tbl_rows = [[cell] for cell in content_cells]
            tbl = Table(tbl_rows, colWidths=[540])
            tbl.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
                ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor('#3B82F6')),
                ('LINEBELOW', (0,0), (-1,0), 0.75, colors.HexColor('#93C5FD')),
                ('PADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ]))
            story.append(tbl)
            story.append(Spacer(1, 6))
            
        story.append(Spacer(1, 8))
        
    doc.build(story)
    print(f"Generated: {filename}")

if __name__ == "__main__":
    print("PDF Generator module ready")
