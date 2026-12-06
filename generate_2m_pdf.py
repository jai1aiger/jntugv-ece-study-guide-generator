# -*- coding: utf-8 -*-
import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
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
            self.draw_page_number(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_number(self, page_count):
        if self._pageNumber == 1:
            return  # Skip cover
        self.saveState()
        self.setFont("Helvetica-Bold", 8.5)
        self.setFillColor(colors.HexColor("#2C5282"))
        self.drawString(54, 11 * 72 - 36, "JNTUGV (R23) DIVP | 2-MARK QUESTION BANK — ALL UNITS")
        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.5)
        self.line(54, 11 * 72 - 42, 8.5 * 72 - 54, 11 * 72 - 42)
        
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.setFont("Helvetica", 8.5)
        self.setFillColor(colors.HexColor("#718096"))
        self.drawRightString(8.5 * 72 - 54, 36, page_str)
        self.drawString(54, 36, "Guaranteed 2-Mark Scoring Solutions | Strict R23 Regulation Standard")
        self.line(54, 46, 8.5 * 72 - 54, 46)
        self.restoreState()

def build_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=28,
        textColor=colors.HexColor('#1A365D'),
        alignment=1,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#2B6CB0'),
        alignment=1,
        spaceAfter=18
    )

    meta_style = ParagraphStyle(
        'CoverMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor('#4A5568'),
        alignment=1
    )

    h1_style = ParagraphStyle(
        'UnitBannerTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#FFFFFF')
    )

    q_style = ParagraphStyle(
        'Question',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#1A365D'),
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )

    ans_style = ParagraphStyle(
        'Answer',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=5
    )

    formula_callout = ParagraphStyle(
        'Formula',
        parent=styles['Normal'],
        fontName='Courier-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#742A2A'),
        spaceAfter=3
    )

    def banner(title):
        p = Paragraph(f"<b>{title}</b>", h1_style)
        t = Table([[p]], colWidths=[504])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#1A365D')),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        return t

    def box(txt):
        p = Paragraph(txt, formula_callout)
        t = Table([[p]], colWidths=[504])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFF5F5')),
            ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor('#FEB2B2')),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        return t

    story = []

    # ================= COVER =================
    story.append(Spacer(1, 35))
    story.append(Paragraph("DIGITAL IMAGE AND VIDEO PROCESSING (DIVP)", title_style))
    story.append(Paragraph("100% GUARANTEED 2-MARK EXAM QUESTION BANK — ALL UNITS<br/><b>JNTUGV (R23 Regulation) / JNTUK (R19) — IV B.Tech I Sem (ECE)</b>", subtitle_style))
    story.append(HRFlowable(width="80%", thickness=2, color=colors.HexColor("#2B6CB0"), spaceAfter=20))
    
    meta_text = """
    <b>Subject:</b> Digital Image and Video Processing (ECE)<br/>
    <b>Target:</b> Part-A (Short-Answer 2-Mark Questions with 100% Scoring Accuracy)<br/>
    <b>Units Included:</b> Unit I, Unit II, Unit III, Unit IV, and Unit V<br/>
    <b>Key Features:</b> Exact Definitions, Labeled Formulas, Direct Differences, and Mathematical Properties.
    """
    story.append(Paragraph(meta_text, meta_style))
    story.append(Spacer(1, 20))

    summary_table_data = [
        [Paragraph("<b>Unit</b>", ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white, alignment=1)),
         Paragraph("<b>Unit Name</b>", ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white, alignment=1)),
         Paragraph("<b>Expected Questions</b>", ParagraphStyle('TH', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white, alignment=1))],
        [Paragraph("<b>UNIT I</b>", ParagraphStyle('TC', fontName='Helvetica-Bold', fontSize=8)), Paragraph("Fundamentals of Image Processing &amp; Transforms", ParagraphStyle('TC', fontName='Helvetica', fontSize=8)), Paragraph("Image definition, Sampling, Quantization, DCT, DFT convolution", ParagraphStyle('TC', fontName='Helvetica', fontSize=8))],
        [Paragraph("<b>UNIT II</b>", ParagraphStyle('TC', fontName='Helvetica-Bold', fontSize=8)), Paragraph("Image Enhancement &amp; Segmentation", ParagraphStyle('TC', fontName='Helvetica', fontSize=8)), Paragraph("Negative, Histogram Equalization, Median vs Mean, Laplacian, Hough", ParagraphStyle('TC', fontName='Helvetica', fontSize=8))],
        [Paragraph("<b>UNIT III</b>", ParagraphStyle('TC', fontName='Helvetica-Bold', fontSize=8)), Paragraph("Image Compression Models", ParagraphStyle('TC', fontName='Helvetica', fontSize=8)), Paragraph("Compression Ratio, Redundancies, Entropy, Lossless vs Lossy, JPEG quantizer", ParagraphStyle('TC', fontName='Helvetica', fontSize=8))],
        [Paragraph("<b>UNIT IV</b>", ParagraphStyle('TC', fontName='Helvetica-Bold', fontSize=8)), Paragraph("Basic Steps of Video Processing", ParagraphStyle('TC', fontName='Helvetica', fontSize=8)), Paragraph("Progressive vs Interlaced, Blanking/Sync, 13.5 MHz standard, 4:2:0 subsampling", ParagraphStyle('TC', fontName='Helvetica', fontSize=8))],
        [Paragraph("<b>UNIT V</b>", ParagraphStyle('TC', fontName='Helvetica-Bold', fontSize=8)), Paragraph("2-D Motion Estimation &amp; Video Coding", ParagraphStyle('TC', fontName='Helvetica', fontSize=8)), Paragraph("2-D Motion vs Optical Flow, OFCE, Aperture problem, Full Search vs TSS, I/P/B frames", ParagraphStyle('TC', fontName='Helvetica', fontSize=8))]
    ]
    st = Table(summary_table_data, colWidths=[65, 230, 209])
    st.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2B6CB0')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E0')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F7FAFC'), colors.HexColor('#FFFFFF')])
    ]))
    story.append(st)
    story.append(PageBreak())

    # ================= UNIT I =================
    story.append(banner("UNIT I: FUNDAMENTALS OF IMAGE PROCESSING &amp; IMAGE TRANSFORMS"))
    story.append(Spacer(1, 4))

    u1_questions = [
        ("1. Define a Digital Image.",
         "A digital image is a two-dimensional function f(x, y), where x and y are spatial coordinates and the amplitude of f at any pair of coordinates (x, y) is called the intensity or gray level. When x, y and the intensity values are all finite and discrete, the image is called a <b>digital image</b>. Its elements are called <b>pixels</b> (picture elements)."),

        ("2. Define Image Sampling and Image Quantization.",
         "<b>Sampling:</b> The digitization of the coordinate values (x, y), which determines the spatial resolution (number of rows M and columns N).<br/>"
         "<b>Quantization:</b> The digitization of the continuous intensity (amplitude) values into L discrete integer levels (typically L = 2^k, range [0, L - 1])."),

        ("3. What is False Contouring in digital images?",
         "False contouring is an artifact that appears as artificial ridge-like boundary steps in smooth image regions when an insufficient number of quantization gray levels is used (typically visible below 16 to 32 levels)."),

        ("4. State the Energy Compaction property of the DCT.",
         "Energy compaction refers to the property of the Discrete Cosine Transform (DCT) where almost all of the visual energy of an image block is concentrated into a very small number of low-frequency transform coefficients (chiefly the DC term at (0,0))."),

        ("5. State the 2-D Convolution Theorem of the DFT.",
         "Spatial circular convolution equals point-by-point multiplication in the frequency domain:<br/>"
         "<b>f(x, y) * h(x, y) &lt;==&gt; F(u, v) . H(u, v)</b><br/>"
         "To prevent circular wraparound error, both functions must be zero-padded to P &gt;= M + A - 1 and Q &gt;= N + B - 1.")
    ]
    for q, a in u1_questions:
        story.append(Paragraph(f"<b>{q}</b>", q_style))
        story.append(Paragraph(a, ans_style))

    story.append(Spacer(1, 6))

    # ================= UNIT II =================
    story.append(banner("UNIT II: IMAGE PROCESSING TECHNIQUES (ENHANCEMENT &amp; SEGMENTATION)"))
    story.append(Spacer(1, 4))

    u2_questions = [
        ("1. Define Spatial Domain and Frequency Domain processing.",
         "<b>Spatial Domain:</b> Direct manipulation of pixels in the physical coordinate plane: g(x, y) = T[f(x, y)].<br/>"
         "<b>Frequency Domain:</b> Modifying the Fourier transform coefficients of an image using a filter transfer function H(u, v), followed by the inverse transform: g(x, y) = IDFT[F(u, v) . H(u, v)]."),

        ("2. What is an Image Negative? Write its formula for an 8-bit image.",
         "An image negative reverses brightness levels—dark areas become bright, and bright areas become dark. It is used to highlight white details in dark backgrounds (e.g., medical X-rays).<br/>"
         "<b>Formula:</b> s = (L - 1) - r = 255 - r (for 8-bit images, where L = 2^8 = 256)."),

        ("3. What is the main objective of Histogram Equalization (HE)?",
         "The objective is to automatically enhance global dynamic contrast by spreading and flattening clustered gray levels uniformly over the entire scale [0, L - 1].<br/>"
         "<b>Discrete Formula:</b> s_k = round[ (L - 1) Sum_{j=0}^k (n_j / MN) ]"),

        ("4. Differentiate Correlation and Convolution in spatial filtering.",
         "<b>Correlation:</b> Directly slides the filter mask w(s, t) over image f(x, y) and computes the sum of products: g(x, y) = Sum_s Sum_t w(s, t) * f(x+s, y+t).<br/>"
         "<b>Convolution:</b> Rotates the filter mask by 180 degrees first before computing the sum of products: g(x, y) = Sum_s Sum_t w(s, t) * f(x-s, y-t).<br/>"
         "<i>Note:</i> For symmetric masks (Gaussian, averaging), Correlation equals Convolution."),

        ("5. Why is the Median Filter superior to the Mean Filter for Salt-and-Pepper noise?",
         "The <b>Mean filter</b> averages all neighborhood pixels; extreme noise spikes (0 or 255) corrupt the sum and blur edges.<br/>"
         "The <b>Median filter</b> sorts values and picks the middle element, <b>completely discarding extreme outliers</b> without blurring sharp boundaries."),

        ("6. Write the 3x3 standard Laplacian mask and its sharpening equation.",
         "Standard 4-neighbor Laplacian Mask: [0, 1, 0; 1, -4, 1; 0, 1, 0].<br/>"
         "<b>Sharpening Equation:</b> g(x, y) = f(x, y) - Laplacian[f(x, y)] (when mask center is -4). It subtracts the second derivative to boost sharp edge discontinuities."),

        ("7. What is Highboost Filtering? Write its governing equation.",
         "Highboost filtering is an edge enhancement method where a scaled version of an edge mask (original minus blurred) is added back to the original image:<br/>"
         "<b>g(x, y) = f(x, y) + k * [f(x, y) - f_bar(x, y)]</b><br/>"
         "For k = 1: Unsharp Masking. For k &gt; 1: Highboost Filtering (strongly boosts edges while keeping original background tones)."),

        ("8. Why does the Gaussian Lowpass Filter (GLPF) have zero ringing compared to the Ideal Lowpass Filter (ILPF)?",
         "The <b>ILPF</b> has an abrupt step cutoff, which manifests as a <b>sinc function</b> in the spatial domain; its side lobes cause visible ringing ripples.<br/>"
         "The <b>GLPF</b> has a smooth bell curve H(u, v) = exp(-D^2 / 2D_0^2). The inverse Fourier transform of a Gaussian is another smooth Gaussian, producing <b>zero ringing</b>."),

        ("9. State the normal parameter equation used in the Hough Transform.",
         "<b>x * cos(theta) + y * sin(theta) = rho</b>, where rho is the perpendicular distance from the origin to the line and theta is the normal angle. The normal form is used because slope-intercept form (y = mx + c) fails for vertical lines (slope -&gt; infinity)."),

        ("10. State the five mathematical conditions required for valid image segmentation.",
         "For image domain R partitioned into subregions R_1, R_2, ..., R_n:<br/>"
         "1. Union_{i=1}^n R_i = R (Every pixel belongs to some region).<br/>"
         "2. Each R_i is a connected set.<br/>"
         "3. R_i Intersect R_j = Empty set for all i != j (Regions do not overlap).<br/>"
         "4. Q(R_i) = TRUE (All pixels in region R_i share common similarity property Q).<br/>"
         "5. Q(R_i Union R_j) = FALSE for adjacent regions (Adjacent regions have distinct properties).")
    ]
    for q, a in u2_questions:
        story.append(Paragraph(f"<b>{q}</b>", q_style))
        story.append(Paragraph(a, ans_style))

    story.append(PageBreak())

    # ================= UNIT III =================
    story.append(banner("UNIT III: IMAGE COMPRESSION MODELS"))
    story.append(Spacer(1, 4))

    u3_questions = [
        ("1. Define Compression Ratio (C) and Relative Redundancy (R).",
         "<b>Compression Ratio (C):</b> C = b / b', where b is original bit count and b' is compressed bit count.<br/>"
         "<b>Relative Redundancy (R):</b> R = 1 - (1 / C). (Example: If C = 8:1, R = 1 - 1/8 = 0.875 or 87.5% redundant data)."),

        ("2. List the three fundamental data redundancies in digital images.",
         "1. <b>Coding Redundancy:</b> Assigning suboptimal, fixed-length code lengths to symbols regardless of occurrence probability.<br/>"
         "2. <b>Interpixel (Spatial / Temporal) Redundancy:</b> Strong statistical correlation among neighboring pixels or successive video frames.<br/>"
         "3. <b>Psychovisual Redundancy:</b> Subtle intensity variations that human visual perception ignores. Removing it is lossy."),

        ("3. State Shannon's Entropy equation and its practical significance.",
         "<b>Entropy Equation:</b> H = - Sum_{k=0}^{L-1} p(r_k) log_2 [p(r_k)] bits/symbol.<br/>"
         "<i>Significance:</i> Sets the <b>absolute theoretical minimum average bits per symbol</b> needed to encode a source losslessly without error."),

        ("4. Differentiate Lossless and Lossy Compression.",
         "<b>Lossless:</b> Exact reconstruction (f_hat = f); no quantizer; low compression ratio (2:1 to 5:1); used for medical/legal images (PNG, GIF).<br/>"
         "<b>Lossy:</b> Approximated reconstruction (f_hat approx f); contains an irreversible quantizer; high compression (10:1 to 100:1); used for photos/video (JPEG, MP4)."),

        ("5. What is Run-Length Coding (RLC)? Where is it used?",
         "Run-Length Coding is a lossless technique that replaces sequences of repeated identical pixel values with a pair: <b>(value, run length)</b>. Example: A row with ten 255s is coded as (255, 10). Used in Facsimile (FAX) transmission and JPEG AC zero runs."),

        ("6. What is the role of the Quantizer in JPEG compression?",
         "The quantizer reduces psychovisual redundancy by dividing 2-D DCT frequency coefficients by values in a quantization matrix Z(u, v) and rounding: F_q(u, v) = round[ F(u, v) / Z(u, v) ]. It sets unnoticeable high frequencies to 0. <b>This is the only lossy step in JPEG.</b>"),

        ("7. Why is Zig-Zag scanning performed on quantized DCT coefficients?",
         "Zig-zag scanning converts the 8x8 2D matrix of coefficients into a 1D sequence in ascending order of frequency. Because high-frequency coefficients are mostly zeros, zig-zag scanning bunches all zeros at the end so they can be coded with a single <b>End-Of-Block (EOB)</b> code."),

        ("8. Compare JPEG and JPEG-2000 standards.",
         "<b>JPEG:</b> Uses 8x8 block-based Discrete Cosine Transform (DCT); suffers from blocking boundary artifacts at high compression.<br/>"
         "<b>JPEG-2000:</b> Uses full-image Discrete Wavelet Transform (DWT); has no blocking artifacts, provides superior visual quality, and enables progressive multi-resolution display.")
    ]
    for q, a in u3_questions:
        story.append(Paragraph(f"<b>{q}</b>", q_style))
        story.append(Paragraph(a, ans_style))

    story.append(Spacer(1, 6))

    # ================= UNIT IV =================
    story.append(banner("UNIT IV: BASIC STEPS OF VIDEO PROCESSING"))
    story.append(Spacer(1, 4))

    u4_questions = [
        ("1. Define a video signal mathematically.",
         "A video is a time-varying sequence of 2-D image frames displayed fast enough for persistence of vision: <b>video = psi(x, y, t)</b>, where x, y are spatial coordinates and t represents the time axis."),

        ("2. What is Persistence of Vision? What frame rate is required for continuous motion?",
         "Persistence of vision is the physiological retention of an optical image on the retina for approximately 1/16 second after light stimulus stops. Displaying frames at <b>&gt;= 24 frames/second</b> ensures smooth continuous motion without jerky perception."),

        ("3. Differentiate Progressive Scanning and Interlaced Scanning.",
         "<b>Progressive:</b> Scans all lines sequentially (1, 2, 3, 4...) in a single pass = 1 frame. Clean, used in PC monitors and 1080p.<br/>"
         "<b>Interlaced (2:1):</b> Scans odd lines (1, 3, 5...) as Field 1, then even lines (2, 4, 6...) as Field 2. Eliminates flicker at half the transmission bandwidth. Used in analog TV and 1080i."),

        ("4. What are Blanking and Sync pulses in an analog video signal?",
         "<b>Blanking Pulse:</b> Shuts off the electron beam during horizontal and vertical retrace so return beam lines remain invisible.<br/>"
         "<b>Sync Pulse:</b> 'Blacker-than-black' pulses (H-sync and V-sync) telling the receiver's circuits when a new line or field begins."),

        ("5. Write the formula for Horizontal Line Frequency (f_h) and calculate it for PAL.",
         "<b>Formula:</b> f_h = (Total lines per frame) * (Frames per second).<br/>"
         "For PAL (625 lines, 25 fps): f_h = 625 * 25 = <b>15,625 Hz</b> (Line period T_h = 1 / 15,625 = 64 microseconds)."),

        ("6. Why is 13.5 MHz chosen as the sampling rate in ITU-R BT.601?",
         "1. Exceeds Nyquist rate for both NTSC (2 * 4.2 = 8.4 MHz) and PAL (2 * 5.0 = 10 MHz).<br/>"
         "2. It is an exact integer multiple of the line rates: 13.5 MHz = 858 * 15,734 (NTSC) = 864 * 15,625 (PAL).<br/>"
         "3. Yields exactly 720 active luminance pixels per line in both standards."),

        ("7. What is 4:2:0 Chroma Subsampling? How many samples per pixel does it use?",
         "In 4:2:0 subsampling, chrominance (Cb, Cr) is halved both horizontally and vertically relative to luma (Y).<br/>"
         "It uses <b>1.5 samples per pixel</b> (1 Luma + 0.25 Cb + 0.25 Cr). Used in DVD, H.264, and YouTube."),

        ("8. Write the 3-D rigid motion model equation and state its parameters.",
         "<b>Equation:</b> X' = R * X + T, where R is a 3x3 orthonormal rotation matrix and T = (T_X, T_Y, T_Z)^T is a translation vector.<br/>"
         "Rigid motion has <b>6 parameters</b>: 3 rotation angles (theta_X, theta_Y, theta_Z) + 3 translations (T_X, T_Y, T_Z)."),

        ("9. State the Perspective Projection equations for a pinhole camera.",
         "For focal length F and 3-D object point (X, Y, Z), projected coordinates (x, y) on the image plane are:<br/>"
         "<b>x = (F * X) / Z</b> and <b>y = (F * Y) / Z</b>. It is non-linear due to division by depth Z; distant objects appear smaller."),

        ("10. What is a Lambertian surface? Write its reflection equation.",
         "A Lambertian surface is an ideal matte surface that reflects light equally in all directions: <b>psi = rho * E * cos(theta) = rho * E * (N . L)</b>, where rho is albedo, E is light strength, and theta is the angle between surface normal N and illumination vector L.")
    ]
    for q, a in u4_questions:
        story.append(Paragraph(f"<b>{q}</b>", q_style))
        story.append(Paragraph(a, ans_style))

    story.append(PageBreak())

    # ================= UNIT V =================
    story.append(banner("UNIT V: 2-D MOTION ESTIMATION &amp; VIDEO CODING"))
    story.append(Spacer(1, 4))

    u5_questions = [
        ("1. Differentiate 2-D Motion and Optical Flow.",
         "<b>2-D Motion:</b> The physical projected motion of real 3-D objects onto the camera sensor.<br/>"
         "<b>Optical Flow:</b> The apparent motion of image brightness patterns.<br/>"
         "<i>Difference:</i> A rotating featureless sphere has 2-D motion but zero optical flow. A fixed statue under moving spotlight has optical flow but zero real motion."),

        ("2. State the Optical Flow Constraint Equation (OFCE).",
         "Assuming constant brightness: <b>psi_x * u + psi_y * v + psi_t = 0</b> (or grad(psi) . v + psi_t = 0), where psi_x, psi_y are spatial image gradients, psi_t is frame difference across time, and u, v are horizontal and vertical velocity components."),

        ("3. What is the Aperture Problem in motion estimation?",
         "Because the OFCE has 2 unknowns (u, v) in a single equation, observing motion through a small local window allows estimation of velocity <b>only perpendicular (normal) to an edge</b>: v_perp = -psi_t / |grad(psi)|. Motion parallel to the edge is undetermined."),

        ("4. Compare Lucas-Kanade and Horn-Schunck methods.",
         "<b>Lucas-Kanade:</b> Local method. Assumes (u, v) is constant in a small window. Solved directly using Least Squares. Gives sparse motion at edges/corners.<br/>"
         "<b>Horn-Schunck:</b> Global method. Minimizes an energy functional with a global smoothness term alpha^2. Solved iteratively. Gives a dense motion field."),

        ("5. Define Displaced Frame Difference (DFD) and SAD.",
         "<b>DFD:</b> Intensity error between current frame and motion-compensated reference frame: DFD(x) = psi_k(x) - psi_{k-1}(x - d).<br/>"
         "<b>SAD (Sum of Absolute Differences):</b> SAD = Sum_{x, y} |DFD(x, y)|. Requires no multiplications; highly favored in hardware."),

        ("6. How many candidate points are evaluated in Full Search BMA vs Three-Step Search (TSS) for p = 7?",
         "<b>Full Search (EBMA):</b> Candidates = (2p + 1)^2 = (2*7 + 1)^2 = 15^2 = <b>225 candidates</b>.<br/>"
         "<b>Three-Step Search (TSS):</b> 9 + 8 + 8 = <b>25 candidates</b>. (TSS is 9 times faster)."),

        ("7. What is Multi-Resolution Motion Estimation? Why is it used?",
         "Hierarchical motion estimation constructs an image pyramid (coarse-to-fine). Motion is first estimated at coarse thumbnail levels with a small search range, then refined at higher resolutions using d_l = 2*d_{l+1} + Delta d_l. It drastically cuts computation and handles large displacements without getting trapped in local minima."),

        ("8. Differentiate Waveform-Based Coding and Content-Dependent Coding.",
         "<b>Waveform-Based:</b> Codes pixel values directly without knowledge of scene objects (e.g., MPEG-2, H.264). Works robustly on any generic video.<br/>"
         "<b>Content-Dependent:</b> Identifies and codes individual semantic objects (shape + texture + motion) or 3-D face models (e.g., MPEG-4). Achieves extremely low bitrates."),

        ("9. Differentiate I-frames, P-frames, and B-frames in video coding.",
         "<b>I-frame (Intra):</b> Coded independently like a standalone JPEG photo. Random seek point; uses most bits.<br/>"
         "<b>P-frame (Predicted):</b> Predicted using forward motion compensation from previous I or P frame; uses fewer bits.<br/>"
         "<b>B-frame (Bi-directional):</b> Interpolated using both past and future anchor frames; uses fewest bits."),

        ("10. Why is the video encoder much more complex than the video decoder?",
         "The encoder must execute computationally heavy <b>Motion Estimation (BMA)</b> across billions of pixel candidate comparisons. The decoder performs only <b>Motion Compensation</b> (simply shifting blocks by the received motion vector offsets), requiring virtually no search calculations.")
    ]
    for q, a in u5_questions:
        story.append(Paragraph(f"<b>{q}</b>", q_style))
        story.append(Paragraph(a, ans_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated standalone 2M PDF at {filename}")

if __name__ == '__main__':
    output_pdf = r"c:\Users\pedin\Downloads\Image gen\JNTUGV_DIVP_R23_2Marks_Separate.pdf"
    build_pdf(output_pdf)
