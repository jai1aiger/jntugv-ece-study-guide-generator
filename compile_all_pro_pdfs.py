# -*- coding: utf-8 -*-
import os
import sys
from pro_pdf_builder import build_pro_subject_pdf

# 1. RADAR ENGINEERING
from gen_re import re_data

# ==================== 1. RADAR ENGINEERING ====================
from gen_re import re_data

# Q1: Radar block diagram (Real Textbook Image from TutorialsPoint / Skolnik)
re_data[0]['five_markers'][1]['sections'][0]['image_file'] = 'textbook_images/radar_block.jpg'
re_data[0]['five_markers'][1]['sections'][0]['caption'] = 'Block Diagram of Simple Pulsed Radar System (Ref: M.I. Skolnik / TutorialsPoint)'
re_data[0]['five_markers'][1]['sections'][0]['img_w'] = 300
re_data[0]['five_markers'][1]['sections'][0]['img_h'] = 290

# Unit 2: FMCW Radar Block Diagram (Real Textbook Image)
re_data[1]['five_markers'][1]['sections'][0]['image_file'] = 'textbook_images/fmcw_radar_tp.jpg'
re_data[1]['five_markers'][1]['sections'][0]['caption'] = 'FM-CW Radar System Block Diagram (Ref: M.I. Skolnik / TutorialsPoint)'
re_data[1]['five_markers'][1]['sections'][0]['img_w'] = 280
re_data[1]['five_markers'][1]['sections'][0]['img_h'] = 310

# Unit 3: MTI Radar with Power Amplifier (Real Textbook Image from TutorialsPoint)
re_data[2]['five_markers'][0]['sections'][0]['image_file'] = 'textbook_images/mti_power_amplifier.jpg'
re_data[2]['five_markers'][0]['sections'][0]['caption'] = 'MTI Radar with Power Amplifier Transmitter Block Diagram (Ref: M.I. Skolnik / TutorialsPoint)'
re_data[2]['five_markers'][0]['sections'][0]['img_w'] = 280
re_data[2]['five_markers'][0]['sections'][0]['img_h'] = 330

# Unit 5: CA-CFAR (Real Engineering Scheme from Wikimedia / IEEE standard)
re_data[4]['five_markers'][1]['sections'][0]['image_file'] = 'textbook_images/cfar.png'
re_data[4]['five_markers'][1]['sections'][0]['caption'] = 'Constant False Alarm Rate (CFAR) Detection Architecture (Ref: Wikimedia Commons / IEEE Standard)'
re_data[4]['five_markers'][1]['sections'][0]['img_w'] = 360
re_data[4]['five_markers'][1]['sections'][0]['img_h'] = 200

pdf_re = os.path.join("generated_pdfs", "RADAR Engineering.pdf")
build_pro_subject_pdf(pdf_re, "RADAR Engineering", "R2341044A", re_data)


# ==================== 2. MICROWAVE ENGINEERING & OPTICAL COMMUNICATIONS ====================
from gen_meoc import meoc_data

# Unit 1: Two Cavity Klystron (Real Textbook Image from TutorialsPoint / Liao)
meoc_data[0]['five_markers'][0]['sections'][0]['image_file'] = 'textbook_images/cavity_klystron.jpg'
meoc_data[0]['five_markers'][0]['sections'][0]['caption'] = 'Two-Cavity Klystron Amplifier Construction & Velocity Modulation (Ref: Samuel Y. Liao / TutorialsPoint)'
meoc_data[0]['five_markers'][0]['sections'][0]['img_w'] = 340
meoc_data[0]['five_markers'][0]['sections'][0]['img_h'] = 195

# Unit 3: Magic Tee (Real 3D Textbook Waveguide Image from Wikimedia Commons)
meoc_data[2]['five_markers'][0]['sections'][0]['image_file'] = 'textbook_images/magic_tee.png'
meoc_data[2]['five_markers'][0]['sections'][0]['caption'] = 'Magic Tee (Hybrid Tee) Waveguide Multiport Geometry (Ref: Wikimedia Commons)'
meoc_data[2]['five_markers'][0]['sections'][0]['img_w'] = 340
meoc_data[2]['five_markers'][0]['sections'][0]['img_h'] = 180

# Unit 5: Optical Fiber Acceptance Angle & TIR (Real Textbook Image from Wikimedia Commons)
meoc_data[4]['five_markers'][0]['sections'][0]['image_file'] = 'textbook_images/acceptance_angle_real.png'
meoc_data[4]['five_markers'][0]['sections'][0]['caption'] = 'Light Ray Propagation, Acceptance Angle Cone & Numerical Aperture (Ref: Gerd Keiser / Wikimedia Commons)'
meoc_data[4]['five_markers'][0]['sections'][0]['img_w'] = 390
meoc_data[4]['five_markers'][0]['sections'][0]['img_h'] = 200

pdf_meoc = os.path.join("generated_pdfs", "Microwave Engineering & Optical Communications.pdf")
build_pro_subject_pdf(pdf_meoc, "Microwave Engineering & Optical Communications", "R2341041", meoc_data)


# ==================== 3. DIGITAL IMAGE AND VIDEO PROCESSING ====================
from gen_divp import divp_data

# Unit 4 / 5: Video Encoding Architecture (Real Textbook Diagram from Wikimedia Commons)
divp_data[3]['five_markers'][0]['sections'][0]['image_file'] = 'textbook_images/video_encoder_real.png'
divp_data[3]['five_markers'][0]['sections'][0]['caption'] = 'Typical Hybrid Motion-Compensated Transform Video Encoder Pipeline (Ref: Yao Wang / Wikimedia Commons)'
divp_data[3]['five_markers'][0]['sections'][0]['img_w'] = 420
divp_data[3]['five_markers'][0]['sections'][0]['img_h'] = 195

# Unit 2: Quadtree Segmentation
divp_data[1]['five_markers'][1]['sections'][2]['image_file'] = 'generated_diagrams/divp_quadtree.png'
divp_data[1]['five_markers'][1]['sections'][2]['caption'] = 'Quadtree Decomposition and Region Splitting-Merging Hierarchy (Ref: Gonzalez & Woods)'
divp_data[1]['five_markers'][1]['sections'][2]['img_w'] = 430
divp_data[1]['five_markers'][1]['sections'][2]['img_h'] = 190

# Unit 3: JPEG Pipeline
divp_data[2]['five_markers'][1]['sections'][0]['image_file'] = 'generated_diagrams/divp_jpeg_flow.png'
divp_data[2]['five_markers'][1]['sections'][0]['caption'] = 'Baseline JPEG Transform Coding and Quantization Pipeline (Ref: Gonzalez & Woods)'
divp_data[2]['five_markers'][1]['sections'][0]['img_w'] = 450
divp_data[2]['five_markers'][1]['sections'][0]['img_h'] = 135

pdf_divp = os.path.join("generated_pdfs", "Digital Image and Video Processing.pdf")
build_pro_subject_pdf(pdf_divp, "Digital Image and Video Processing", "R2341042", divp_data)


# 4. E-WASTE MANAGEMENT
from gen_ewm import ewm_data

# Unit 1: Mechanical Separation
ewm_data[0]['five_markers'][0]['sections'][1]['image_file'] = 'generated_diagrams/ewm_mechanical_separation.png'
ewm_data[0]['five_markers'][0]['sections'][1]['caption'] = 'Automated Mechanical Separation and Material Recovery Flowsheet (Ref: R. Johri, TERI)'
ewm_data[0]['five_markers'][0]['sections'][1]['img_w'] = 440
ewm_data[0]['five_markers'][0]['sections'][1]['img_h'] = 195

# Unit 3: Extended Producer Responsibility
ewm_data[2]['five_markers'][0]['sections'][0]['image_file'] = 'generated_diagrams/ewm_epr_cycle.png'
ewm_data[2]['five_markers'][0]['sections'][0]['caption'] = 'Extended Producer Responsibility (EPR) Reverse Logistics and Regulatory Cycle (Ref: CPCB Guidelines)'
ewm_data[2]['five_markers'][0]['sections'][0]['img_w'] = 430
ewm_data[2]['five_markers'][0]['sections'][0]['img_h'] = 190

pdf_ewm = os.path.join("generated_pdfs", "E-Waste Management.pdf")
build_pro_subject_pdf(pdf_ewm, "E-Waste Management", "R2341043", ewm_data)

print("All 4 Professional Re-designed PDFs successfully created!")
