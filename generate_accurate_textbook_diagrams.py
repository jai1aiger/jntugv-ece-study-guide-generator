# -*- coding: utf-8 -*-
"""
Generate professional, textbook-exact diagrams with high resolution,
proper typography, exact alignments, and clear spacing.
Textbook references:
- M.I. Skolnik: Introduction to Radar Systems (McGraw-Hill)
- Samuel Y. Liao: Microwave Devices and Circuits (Pearson)
- Gerd Keiser: Optical Fiber Communications (McGraw-Hill)
- Gonzalez & Woods: Digital Image Processing (Pearson)
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon, Arc
import numpy as np
import os

OUT_DIR = "generated_diagrams"
os.makedirs(OUT_DIR, exist_ok=True)

# Clean, professional styling settings
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300

def draw_block(ax, x, y, w, h, text, title="", fc="#F8FAFC", ec="#1E293B", lw=1.6, text_color="#0F172A", fontsize=9.5, subtext="", sub_color="#475569"):
    # Rounded box
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.15", fc=fc, ec=ec, lw=lw, zorder=2)
    ax.add_patch(box)
    
    cy = y + h/2.0
    if subtext:
        ax.text(x + w/2.0, cy + 0.15*h, text, ha='center', va='center', fontsize=fontsize, fontweight='bold', color=text_color, zorder=3)
        ax.text(x + w/2.0, cy - 0.2*h, subtext, ha='center', va='center', fontsize=fontsize*0.82, color=sub_color, zorder=3)
    else:
        ax.text(x + w/2.0, cy, text, ha='center', va='center', fontsize=fontsize, fontweight='bold', color=text_color, zorder=3)
    return (x, y, w, h)

# 1. RADAR BLOCK DIAGRAM (Skolnik Chapter 1 standard)
def make_pro_radar_block():
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.set_xlim(-0.5, 12.5)
    ax.set_ylim(-0.5, 6.0)
    ax.axis('off')
    
    # Title
    ax.text(6.0, 5.6, "FIG. 1: SIMPLE PULSED RADAR SYSTEM BLOCK DIAGRAM (M.I. Skolnik)", ha='center', fontsize=11, fontweight='bold', color='#1E3A8A')
    
    # Top Row: Transmitter Chain
    draw_block(ax, 0.5, 3.4, 2.0, 1.3, "Pulse\nModulator", fc="#EEF2FF", ec="#4338CA", text_color="#312E81", subtext="Trigger / PRF", sub_color="#4338CA")
    draw_block(ax, 3.3, 3.4, 2.3, 1.3, "Transmitter", fc="#FEF2F2", ec="#DC2626", text_color="#991B1B", subtext="Magnetron / Klystron", sub_color="#B91C1C")
    draw_block(ax, 6.4, 3.4, 1.8, 1.3, "Duplexer", fc="#FFFBEB", ec="#D97706", text_color="#92400E", subtext="TR / ATR Switch", sub_color="#B45309")
    
    # Antenna Feed & Dish
    ax.plot([8.2, 9.4], [4.05, 4.05], color='#D97706', lw=2.2, zorder=2) # Feed line
    ax.plot([9.4, 9.4], [3.6, 4.5], color='#1E293B', lw=2.5, zorder=2)   # Feed horn barrier
    # Parabolic dish arc
    dish_arc = Arc((9.4, 4.05), 1.8, 2.6, angle=0, theta1=-75, theta2=75, color='#0F172A', lw=3.2, zorder=3)
    ax.add_patch(dish_arc)
    ax.text(10.6, 4.05, "Common\nAntenna", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#0F172A')

    # Bottom Row: Superheterodyne Receiver Chain
    draw_block(ax, 6.4, 1.2, 1.8, 1.3, "RF Mixer", fc="#E0F2FE", ec="#0284C7", text_color="#075985", subtext="& Low Noise Amp", sub_color="#0369A1")
    draw_block(ax, 3.5, 1.2, 1.9, 1.3, "Local\nOscillator", fc="#F8FAFC", ec="#475569", text_color="#1E293B", subtext="Stable LO (f_LO)", sub_color="#64748B")
    draw_block(ax, 9.0, 1.2, 2.2, 1.3, "IF Amplifier &\nMatched Filter", fc="#F0FDF4", ec="#16A34A", text_color="#166534", subtext="Bandpass (f_IF)", sub_color="#15803D")
    
    # Video & Display
    draw_block(ax, 9.0, 3.4, 2.2, 1.3, "Display", fc="#FFF7ED", ec="#EA580C", text_color="#9A3412", subtext="PPI Scope", sub_color="#C2410C")
    draw_block(ax, 0.5, 1.2, 2.0, 1.3, "Detector &\nVideo Amp", fc="#FAF5FF", ec="#9333EA", text_color="#6B21A8", subtext="Envelope Detector", sub_color="#7E22CE")

    # Connectors with clear arrows
    def connect_arrow(x1, y1, x2, y2, c="#1E293B", lw=1.8, label=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=lw, color=c, mutation_scale=15), zorder=4)
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 0.15, label, ha='center', va='bottom', fontsize=8, fontweight='bold', color=c)

    # 1. Modulator to Transmitter
    connect_arrow(2.5, 4.05, 3.3, 4.05, c="#4338CA", label="Pulse")
    # 2. Transmitter to Duplexer
    connect_arrow(5.6, 4.05, 6.4, 4.05, c="#DC2626", label="High RF")
    # 3. Duplexer to Antenna
    connect_arrow(8.2, 4.05, 9.3, 4.05, c="#D97706")
    # 4. Echo from Duplexer down to Mixer
    connect_arrow(7.3, 3.4, 7.3, 2.5, c="#D97706", label="Echo")
    # 5. LO to Mixer
    connect_arrow(5.4, 1.85, 6.4, 1.85, c="#475569")
    # 6. Mixer to IF Amplifier
    connect_arrow(8.2, 1.85, 9.0, 1.85, c="#0284C7", label="IF")
    # 7. IF Amplifier to Detector (routed along bottom)
    ax.plot([10.1, 10.1, 1.5, 1.5], [1.2, 0.4, 0.4, 1.2], color='#16A34A', lw=1.6)
    connect_arrow(1.5, 0.4, 1.5, 1.2, c='#16A34A')
    ax.text(5.5, 0.2, "IF Signal to Video Detector", ha='center', fontsize=8.2, fontweight='bold', color='#16A34A')
    
    # 8. Detector to Display (routed left-to-top)
    ax.plot([0.5, 0.1, 0.1, 9.0], [1.85, 1.85, 5.0, 5.0], color='#9333EA', lw=1.6)
    ax.plot([10.1, 10.1], [5.0, 4.7], color='#9333EA', lw=1.6)
    connect_arrow(10.1, 5.0, 10.1, 4.7, c='#9333EA')
    ax.text(5.0, 5.15, "Video Echo Pulses to Display (Z-Axis Brightness Modulation)", ha='center', fontsize=8.2, fontweight='bold', color='#9333EA')

    # 9. Master Sweep Trigger from Modulator to Display
    ax.plot([1.5, 1.5, 11.8, 11.8, 11.2], [3.4, 2.8, 2.8, 4.05, 4.05], color='#4338CA', lw=1.4, ls='--')
    connect_arrow(11.8, 4.05, 11.2, 4.05, c='#4338CA')
    ax.text(6.0, 2.95, "Master Synchronizer / Sweep Trigger (Range Zero-Reference)", ha='center', fontsize=8, fontweight='bold', color='#4338CA')

    fig.savefig(os.path.join(OUT_DIR, "radar_block_diagram.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: radar_block_diagram.png (High Resolution)")

# 2. CA-CFAR ARCHITECTURE (Skolnik Chapter 5 standard)
def make_pro_ca_cfar():
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.set_xlim(-0.5, 14.5)
    ax.set_ylim(-3.2, 5.5)
    ax.axis('off')
    
    ax.text(7.0, 5.1, "FIG. 2: CELL-AVERAGING CONSTANT FALSE ALARM RATE (CA-CFAR) DETECTOR", ha='center', fontsize=11, fontweight='bold', color='#1E3A8A')
    
    # Shift Register Window
    labels = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'G1', 'CUT (Y)', 'G2', 'X7', 'X8', 'X9', 'X10', 'X11', 'X12']
    types = ['lead']*6 + ['guard'] + ['cut'] + ['guard'] + ['lag']*6
    
    for i, (lab, t) in enumerate(zip(labels, types)):
        x_pos = 0.2 + i * 0.92
        if t == 'lead' or t == 'lag':
            fc, ec, tc = '#E0F2FE', '#0284C7', '#0369A1'
        elif t == 'guard':
            fc, ec, tc = '#FEF3C7', '#D97706', '#92400E'
        else: # CUT
            fc, ec, tc = '#FEE2E2', '#DC2626', '#991B1B'
            
        rect = FancyBboxPatch((x_pos, 3.2), 0.82, 0.95, boxstyle="round,pad=0.04,rounding_size=0.08", fc=fc, ec=ec, lw=1.6, zorder=2)
        ax.add_patch(rect)
        ax.text(x_pos + 0.41, 3.675, lab, ha='center', va='center', fontsize=8.5, fontweight='bold', color=tc, zorder=3)

    # Bracket Labels above shift register
    ax.text(2.96, 4.45, "Leading Reference Cells (N/2)", ha='center', fontsize=9.2, fontweight='bold', color='#0284C7')
    ax.plot([0.2, 5.72], [4.28, 4.28], color='#0284C7', lw=1.5)
    
    ax.text(7.0, 4.45, "CUT & Guard", ha='center', fontsize=8.8, fontweight='bold', color='#DC2626')
    ax.plot([5.74, 8.26], [4.28, 4.28], color='#DC2626', lw=1.5)
    
    ax.text(11.04, 4.45, "Lagging Reference Cells (N/2)", ha='center', fontsize=9.2, fontweight='bold', color='#0284C7')
    ax.plot([8.28, 13.8], [4.28, 4.28], color='#0284C7', lw=1.5)

    # Summing Blocks S1 and S2
    draw_block(ax, 1.8, 1.4, 2.3, 0.9, "Sum: S1", fc="#BAE6FD", ec="#0284C7", text_color="#0369A1", subtext="Leading Cells", sub_color="#0284C7")
    draw_block(ax, 9.9, 1.4, 2.3, 0.9, "Sum: S2", fc="#BAE6FD", ec="#0284C7", text_color="#0369A1", subtext="Lagging Cells", sub_color="#0284C7")

    # Arrows from registers to sums
    ax.annotate('', xy=(2.95, 2.3), xytext=(2.95, 3.2),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#0284C7', mutation_scale=14))
    ax.annotate('', xy=(11.05, 2.3), xytext=(11.05, 3.2),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#0284C7', mutation_scale=14))

    # Mean Clutter Estimator Block Z
    draw_block(ax, 5.0, 1.1, 4.0, 1.3, "Mean Clutter Estimator", fc="#F3E8FF", ec="#7E22CE", text_color="#581C87", subtext=r"Z = (S1 + S2) / N", sub_color="#7E22CE", fontsize=10)
    
    # Lines from S1 & S2 to Z
    ax.annotate('', xy=(5.0, 1.75), xytext=(4.1, 1.75),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#7E22CE', mutation_scale=14))
    ax.annotate('', xy=(9.0, 1.75), xytext=(9.9, 1.75),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#7E22CE', mutation_scale=14))

    # Adaptive Threshold Multiplier alpha
    draw_block(ax, 5.4, -0.6, 3.2, 0.9, "Scale Multiplier", fc="#FEF08A", ec="#CA8A04", text_color="#854D0E", subtext=r"T = $\alpha \cdot$ Z", sub_color="#A16207")
    
    ax.annotate('', xy=(7.0, 0.3), xytext=(7.0, 1.1),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#7E22CE', mutation_scale=14))

    # Comparator Block
    draw_block(ax, 5.4, -2.2, 3.2, 0.9, "Decision Comparator", fc="#DCFCE7", ec="#16A34A", text_color="#14532D", subtext=r"Test: Y $\geq$ T ?", sub_color="#15803D")

    ax.annotate('', xy=(7.0, -1.3), xytext=(7.0, -0.6),
                arrowprops=dict(arrowstyle="-|>", lw=1.6, color='#CA8A04', mutation_scale=14))

    # Route CUT Signal (Y) down to Comparator
    cut_x = 0.2 + 7 * 0.92 + 0.41 # CUT center X = 7.05
    ax.plot([cut_x, cut_x, 4.4, 4.4, 5.4], [3.2, 2.7, 2.7, -1.75, -1.75], color='#DC2626', lw=1.8, ls='--')
    ax.annotate('', xy=(5.4, -1.75), xytext=(5.1, -1.75),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#DC2626', mutation_scale=14))
    ax.text(4.25, 0.4, "Target Echo Signal (Y) from CUT", rotation=90, va='center', ha='right', fontsize=8.5, fontweight='bold', color='#DC2626')

    # Final Decisions
    ax.annotate('', xy=(11.5, -1.5), xytext=(8.6, -1.5),
                arrowprops=dict(arrowstyle="-|>", lw=2.0, color='#16A34A', mutation_scale=15))
    ax.text(11.7, -1.5, "TARGET DETECTED!\n(Hypothesis H1)", va='center', fontsize=9.2, fontweight='bold', color='#15803D')

    ax.annotate('', xy=(11.5, -2.1), xytext=(8.6, -2.1),
                arrowprops=dict(arrowstyle="-|>", lw=2.0, color='#64748B', mutation_scale=15))
    ax.text(11.7, -2.1, "NOISE ONLY\n(Hypothesis H0)", va='center', fontsize=9.2, fontweight='bold', color='#475569')

    fig.savefig(os.path.join(OUT_DIR, "radar_ca_cfar.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: radar_ca_cfar.png (High Resolution)")

# 3. COHERENT MTI RADAR BLOCK DIAGRAM (Skolnik Chapter 3)
def make_pro_mti_block():
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.set_xlim(-0.5, 12.5)
    ax.set_ylim(-0.5, 6.0)
    ax.axis('off')
    
    ax.text(6.0, 5.6, "FIG. 3: COHERENT MTI RADAR WITH POWER AMPLIFIER TRANSMITTER (M.I. Skolnik)", ha='center', fontsize=10.5, fontweight='bold', color='#1E3A8A')
    
    # STALO & COHO
    draw_block(ax, 3.6, 4.0, 2.2, 1.2, "STALO", fc="#F8FAFC", ec="#334155", text_color="#0F172A", subtext="Stable LO (f_l)", sub_color="#475569")
    draw_block(ax, 0.6, 2.3, 2.0, 1.2, "COHO", fc="#F8FAFC", ec="#334155", text_color="#0F172A", subtext="Coherent Osc (f_c)", sub_color="#475569")
    
    # Upconverter Mixer & Transmitter
    draw_block(ax, 3.6, 2.3, 2.2, 1.2, "Mixer (Upconv)", fc="#E0F2FE", ec="#0284C7", text_color="#0369A1", subtext="f_l + f_c", sub_color="#0284C7")
    draw_block(ax, 6.4, 2.3, 2.2, 1.2, "Power Amplifier", fc="#FEF2F2", ec="#DC2626", text_color="#991B1B", subtext="Klystron / TWT", sub_color="#B91C1C")
    draw_block(ax, 9.2, 2.3, 1.6, 1.2, "Duplexer", fc="#FFFBEB", ec="#D97706", text_color="#92400E", subtext="TR Tube", sub_color="#B45309")
    
    # Antenna
    ax.plot([10.8, 11.4], [2.9, 2.9], color='#D97706', lw=2.2)
    dish_arc = Arc((11.4, 2.9), 1.6, 2.2, angle=0, theta1=-75, theta2=75, color='#0F172A', lw=3.0)
    ax.add_patch(dish_arc)
    ax.text(12.0, 2.9, "Antenna", va='center', fontsize=9, fontweight='bold')

    # Receiver Path
    draw_block(ax, 9.2, 0.6, 1.8, 1.2, "Rx Mixer", fc="#E0F2FE", ec="#0284C7", text_color="#0369A1", subtext="Down to IF", sub_color="#0284C7")
    draw_block(ax, 6.4, 0.6, 2.2, 1.2, "Phase Detector", fc="#DCFCE7", ec="#16A34A", text_color="#14532D", subtext="Bipolar Video", sub_color="#15803D")
    draw_block(ax, 3.6, 0.6, 2.2, 1.2, "Delay Canceller", fc="#F3E8FF", ec="#7E22CE", text_color="#581C87", subtext="T = 1 / f_p", sub_color="#7E22CE")
    draw_block(ax, 0.6, 0.6, 2.0, 1.2, "MTI Display", fc="#FFF7ED", ec="#EA580C", text_color="#9A3412", subtext="PPI / A-Scope", sub_color="#C2410C")

    def arrow(x1, y1, x2, y2, c="#1E293B", lw=1.6):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=lw, color=c, mutation_scale=14), zorder=4)

    # Connections
    arrow(4.7, 4.0, 4.7, 3.5) # STALO to up-mixer
    # STALO to Rx mixer
    ax.plot([5.8, 10.1, 10.1], [4.6, 4.6, 1.8], color='#334155', lw=1.5)
    arrow(10.1, 1.8, 10.1, 1.8)
    
    arrow(2.6, 2.9, 3.6, 2.9) # COHO to up-mixer
    arrow(5.8, 2.9, 6.4, 2.9) # Mixer to Amp
    arrow(8.6, 2.9, 9.2, 2.9) # Amp to Duplexer
    arrow(10.8, 2.9, 11.3, 2.9) # to Antenna
    
    arrow(10.0, 2.3, 10.0, 1.8) # Duplexer to Rx mixer
    arrow(9.2, 1.2, 8.6, 1.2)   # Rx mixer to Phase detector
    arrow(6.4, 1.2, 5.8, 1.2)   # Phase detector to Delay canceller
    arrow(3.6, 1.2, 2.6, 1.2)   # Canceller to Display
    
    # COHO Reference to Phase Detector
    ax.plot([1.6, 1.6, 7.5, 7.5], [2.3, 0.1, 0.1, 0.6], color='#334155', lw=1.4, ls='--')
    arrow(7.5, 0.1, 7.5, 0.6, c='#334155')
    ax.text(4.5, 0.22, "COHO Reference Phase (f_c)", ha='center', fontsize=8, fontweight='bold', color='#334155')

    fig.savefig(os.path.join(OUT_DIR, "radar_mti_block.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: radar_mti_block.png (High Resolution)")

# 4. KLYSTRON VELOCITY MODULATION (Samuel Y. Liao Chapter 9)
def make_pro_klystron():
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-0.5, 5.5)
    ax.axis('off')
    
    ax.text(5.5, 5.1, "FIG. 4: TWO-CAVITY KLYSTRON AMPLIFIER ARCHITECTURE (Samuel Y. Liao)", ha='center', fontsize=11, fontweight='bold', color='#1E3A8A')

    # Cathode & Anode Gun
    draw_block(ax, 0.4, 1.8, 1.2, 1.4, "Cathode", fc="#334155", ec="#0F172A", text_color="white", subtext=r"-V0 (Beam Gun)", sub_color="#94A3B8")
    
    # Beam path
    ax.fill_between([1.6, 10.0], [2.15, 2.15], [2.85, 2.85], color='#FEF08A', alpha=0.6, zorder=1)
    ax.plot([1.6, 10.0], [2.5, 2.5], color='#EAB308', lw=1.5, ls='--', zorder=1)

    # Buncher Cavity
    draw_block(ax, 2.5, 0.8, 1.6, 3.4, "Buncher\nCavity", fc="#BAE6FD", ec="#0284C7", text_color="#0369A1", subtext="RF Input\nV1 sin(wt)", sub_color="#0284C7")
    
    # Catcher Cavity
    draw_block(ax, 7.4, 0.8, 1.6, 3.4, "Catcher\nCavity", fc="#BBF7D0", ec="#16A34A", text_color="#14532D", subtext="RF Output\nEfficiency 58%", sub_color="#15803D")

    # Collector
    draw_block(ax, 9.8, 1.6, 1.2, 1.8, "Collector", fc="#FED7AA", ec="#EA580C", text_color="#9A3412", subtext="Heat Sink", sub_color="#C2410C")

    # Drift Space & Bunches Illustration
    ax.text(5.35, 3.6, "Electron Bunches Form Here", ha='center', fontsize=9.2, fontweight='bold', color='#B45309')
    # Draw 3 packet bunches in drift space
    for bx in [4.5, 5.3, 6.1]:
        ellipse = patches.Ellipse((bx, 2.5), 0.35, 0.6, color='#DC2626', alpha=0.75, zorder=2)
        ax.add_patch(ellipse)
    ax.text(5.3, 1.9, "High Density Charge Bunches", ha='center', fontsize=8, fontweight='bold', color='#DC2626')

    # Distance Bracket L
    ax.annotate('', xy=(7.4, 0.4), xytext=(4.1, 0.4),
                arrowprops=dict(arrowstyle="<->", lw=1.6, color='#1E293B'))
    ax.text(5.75, 0.15, "Drift Space Length (L)", ha='center', fontsize=8.8, fontweight='bold')

    fig.savefig(os.path.join(OUT_DIR, "meoc_two_cavity_klystron.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: meoc_two_cavity_klystron.png (High Resolution)")

# 5. OPTICAL FIBER TIR (Gerd Keiser Chapter 2)
def make_pro_fiber():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-0.5, 4.8)
    ax.axis('off')
    
    ax.text(5.5, 4.4, "FIG. 5: RAY PROPAGATION IN OPTICAL FIBER VIA TOTAL INTERNAL REFLECTION (Gerd Keiser)", ha='center', fontsize=10.5, fontweight='bold', color='#1E3A8A')

    # Cladding Upper
    ax.add_patch(patches.Rectangle((2.0, 2.8), 9.0, 1.1, fc='#E0F2FE', ec='#0284C7', lw=1.8))
    ax.text(6.5, 3.35, "Cladding (Refractive Index n2)", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#0369A1')

    # Core
    ax.add_patch(patches.Rectangle((2.0, 1.0), 9.0, 1.8, fc='#FEF9C3', ec='#CA8A04', lw=1.8))
    ax.text(6.5, 1.9, "Core (Refractive Index n1 > n2)", ha='center', va='center', fontsize=10, fontweight='bold', color='#854D0E')

    # Cladding Lower
    ax.add_patch(patches.Rectangle((2.0, -0.1), 9.0, 1.1, fc='#E0F2FE', ec='#0284C7', lw=1.8))
    ax.text(6.5, 0.45, "Cladding (Refractive Index n2)", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#0369A1')

    # Ray Traces
    rx = [0.2, 2.0, 4.5, 7.0, 9.5, 10.8]
    ry = [1.2, 1.9, 2.8, 1.0, 2.8, 2.2]
    ax.plot(rx, ry, color='#DC2626', lw=2.6, zorder=3)
    
    # Normal lines at reflection points
    ax.plot([4.5, 4.5], [2.4, 3.2], 'k:', lw=1.4)
    ax.plot([7.0, 7.0], [0.6, 1.4], 'k:', lw=1.4)

    # Acceptance Cone
    ax.plot([2.0, 0.2], [1.9, 2.6], color='#D97706', lw=1.6, ls='--')
    ax.plot([2.0, 0.2], [1.9, 1.2], color='#D97706', lw=1.6, ls='--')
    cone_arc = Arc((2.0, 1.9), 1.6, 1.4, angle=0, theta1=155, theta2=205, color='#DC2626', lw=2.0)
    ax.add_patch(cone_arc)
    ax.text(0.7, 2.05, r"Acceptance Cone $\theta_a$", fontsize=8.8, fontweight='bold', color='#DC2626')

    # Critical Angle Annotation
    ax.text(4.9, 2.9, r"$\phi \geq \phi_c = \sin^{-1}(n_2 / n_1)$", fontsize=8.8, fontweight='bold', color='#1E293B')

    # NA Formula Box
    formula = r"Numerical Aperture: $\mathrm{NA} = \sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}$"
    ax.text(5.5, -0.3, formula, ha='center', fontsize=10, fontweight='bold', color='#1E3A8A',
            bbox=dict(boxstyle="round,pad=0.4", fc="#EFF6FF", ec="#3B82F6", lw=1.4))

    fig.savefig(os.path.join(OUT_DIR, "meoc_fiber_propagation.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: meoc_fiber_propagation.png (High Resolution)")

# 6. JPEG PIPELINE (Gonzalez & Woods Chapter 8)
def make_pro_jpeg():
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_xlim(-0.2, 12.2)
    ax.set_ylim(-0.4, 3.2)
    ax.axis('off')
    
    ax.text(6.0, 2.9, "FIG. 6: BASELINE JPEG LOSSLESS & LOSSY ENCODING PIPELINE (Gonzalez & Woods)", ha='center', fontsize=10.5, fontweight='bold', color='#1E3A8A')

    blocks = [
        ("RGB to YCbCr", 0.1, 0.7, 1.7, 1.4, "#EEF2FF", "#4338CA", "Color Transform"),
        ("8x8 Block\nPartition", 2.1, 0.7, 1.7, 1.4, "#F8FAFC", "#475569", "Subsampling"),
        ("Forward\n2D-DCT", 4.1, 0.7, 1.7, 1.4, "#E0F2FE", "#0284C7", "Energy Compaction"),
        ("Quantization", 6.1, 0.7, 1.8, 1.4, "#FEF2F2", "#DC2626", "Quant Table Q(u,v)"),
        ("Zig-Zag Scan", 8.2, 0.7, 1.7, 1.4, "#FFFBEB", "#D97706", "Run-Length Zero"),
        ("Entropy Coder", 10.2, 0.7, 1.8, 1.4, "#F0FDF4", "#16A34A", "Huffman Tables")
    ]
    
    for text, x, y, w, h, fc, ec, sub in blocks:
        draw_block(ax, x, y, w, h, text, fc=fc, ec=ec, text_color="#0F172A", subtext=sub, sub_color=ec, fontsize=8.8)

    for i in range(len(blocks)-1):
        x1 = blocks[i][1] + blocks[i][3]
        x2 = blocks[i+1][1]
        ax.annotate('', xy=(x2, 1.4), xytext=(x1, 1.4),
                    arrowprops=dict(arrowstyle="-|>", lw=1.8, color='#0F172A', mutation_scale=14))

    # Highlight Quantization as Lossy
    ax.annotate("LOSSY STAGE (Irreversible Psycho-Visual Discard)", xy=(7.0, 2.1), xytext=(7.0, 2.45),
                arrowprops=dict(arrowstyle="->", lw=1.4, color='#DC2626'),
                ha='center', fontsize=8.2, fontweight='bold', color='#DC2626')

    fig.savefig(os.path.join(OUT_DIR, "divp_jpeg_flow.png"), dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print("Regenerated: divp_jpeg_flow.png (High Resolution)")

if __name__ == "__main__":
    make_pro_radar_block()
    make_pro_ca_cfar()
    make_pro_mti_block()
    make_pro_klystron()
    make_pro_fiber()
    make_pro_jpeg()
    print("All professional diagrams successfully regenerated.")
