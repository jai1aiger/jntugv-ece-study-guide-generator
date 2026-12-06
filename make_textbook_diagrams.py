# -*- coding: utf-8 -*-
"""
Generate publication-quality diagrams matching Skolnik, Liao, Keiser, Gonzalez & Woods textbooks.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Arrow
import numpy as np
import os

OUT_DIR = "generated_diagrams"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

def save_fig(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Generated: {name}")

# ==================== RADAR ENGINEERING (Skolnik) ====================

def gen_ca_cfar():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.set_xlim(-0.5, 14.5)
    ax.set_ylim(-2.5, 5.5)
    ax.axis('off')
    
    # Draw shift register cells
    labels = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'G1', 'CUT (Y)', 'G2', 'X7', 'X8', 'X9', 'X10', 'X11', 'X12']
    types = ['lead']*6 + ['guard'] + ['cut'] + ['guard'] + ['lag']*6
    
    for i, (lab, t) in enumerate(zip(labels, types)):
        if t == 'lead':
            fc, ec = '#E0F2FE', '#0284C7'
        elif t == 'guard':
            fc, ec = '#FEF3C7', '#D97706'
        elif t == 'cut':
            fc, ec = '#FEE2E2', '#DC2626'
        else:
            fc, ec = '#E0F2FE', '#0284C7'
        rect = FancyBboxPatch((i*0.95, 3.2), 0.85, 0.9, boxstyle="round,pad=0.04", fc=fc, ec=ec, lw=1.5)
        ax.add_patch(rect)
        ax.text(i*0.95 + 0.425, 3.65, lab, ha='center', va='center', fontsize=8, fontweight='bold', color='#0F172A')
    
    # Labels for regions
    ax.text(2.6, 4.6, 'Leading Reference Cells (N/2)', ha='center', va='center', fontsize=9, fontweight='bold', color='#0369A1')
    ax.text(6.4, 4.6, 'Guard', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#B45309')
    ax.text(7.35, 4.6, 'Cell Under Test', ha='center', va='center', fontsize=9, fontweight='bold', color='#B91C1C')
    ax.text(8.3, 4.6, 'Guard', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#B45309')
    ax.text(11.8, 4.6, 'Lagging Reference Cells (N/2)', ha='center', va='center', fontsize=9, fontweight='bold', color='#0369A1')

    # Summing blocks
    ax.annotate('', xy=(2.6, 1.8), xytext=(2.6, 3.1), arrowprops=dict(arrowstyle="->", lw=1.5, color='#0284C7'))
    rect_s1 = FancyBboxPatch((1.6, 1.1), 2.0, 0.7, boxstyle="round,pad=0.05", fc='#BAE6FD', ec='#0284C7', lw=1.5)
    ax.add_patch(rect_s1)
    ax.text(2.6, 1.45, 'Sum Lead: S1', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#0369A1')

    ax.annotate('', xy=(11.8, 1.8), xytext=(11.8, 3.1), arrowprops=dict(arrowstyle="->", lw=1.5, color='#0284C7'))
    rect_s2 = FancyBboxPatch((10.8, 1.1), 2.0, 0.7, boxstyle="round,pad=0.05", fc='#BAE6FD', ec='#0284C7', lw=1.5)
    ax.add_patch(rect_s2)
    ax.text(11.8, 1.45, 'Sum Lag: S2', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#0369A1')

    # Mean Noise Level Estimator Z
    rect_z = FancyBboxPatch((5.4, 0.9), 3.9, 0.9, boxstyle="round,pad=0.05", fc='#F3E8FF', ec='#7E22CE', lw=1.5)
    ax.add_patch(rect_z)
    ax.text(7.35, 1.35, 'Mean Clutter Estimator\nZ = (S1 + S2) / N', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#581C87')
    
    # Connecting S1 and S2 to Z
    ax.plot([2.6, 5.3], [1.45, 1.45], color='#7E22CE', lw=1.5)
    ax.annotate('', xy=(5.4, 1.45), xytext=(5.3, 1.45), arrowprops=dict(arrowstyle="->", lw=1.5, color='#7E22CE'))
    ax.plot([11.8, 9.4], [1.45, 1.45], color='#7E22CE', lw=1.5)
    ax.annotate('', xy=(9.3, 1.45), xytext=(9.4, 1.45), arrowprops=dict(arrowstyle="->", lw=1.5, color='#7E22CE'))

    # Threshold Scale Multiplier alpha
    ax.annotate('', xy=(7.35, -0.4), xytext=(7.35, 0.8), arrowprops=dict(arrowstyle="->", lw=1.5, color='#7E22CE'))
    rect_t = FancyBboxPatch((5.7, -1.0), 3.3, 0.6, boxstyle="round,pad=0.05", fc='#FEF08A', ec='#CA8A04', lw=1.5)
    ax.add_patch(rect_t)
    ax.text(7.35, -0.7, r'Threshold: T = $\alpha \cdot$ Z', ha='center', va='center', fontsize=9, fontweight='bold', color='#854D0E')

    # Comparator
    rect_cmp = FancyBboxPatch((6.0, -2.1), 2.7, 0.7, boxstyle="round,pad=0.05", fc='#DCFCE7', ec='#16A34A', lw=1.5)
    ax.add_patch(rect_cmp)
    ax.text(7.35, -1.75, 'Comparator: Y >= T ?', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#14532D')
    
    # Arrow from CUT Y down to Comparator
    ax.plot([7.07, 4.8, 4.8, 5.9], [3.1, 3.1, -1.75, -1.75], color='#DC2626', lw=1.5, ls='--')
    ax.annotate('', xy=(6.0, -1.75), xytext=(5.8, -1.75), arrowprops=dict(arrowstyle="->", lw=1.5, color='#DC2626'))
    ax.text(4.7, 0.2, 'Target Signal (Y)', rotation=90, va='center', ha='right', fontsize=8, color='#DC2626', fontweight='bold')
    
    # Arrow from T to CMP
    ax.annotate('', xy=(7.35, -1.35), xytext=(7.35, -1.05), arrowprops=dict(arrowstyle="->", lw=1.5, color='#CA8A04'))
    
    # Outputs
    ax.annotate('Target Detected!', xy=(10.5, -1.5), xytext=(8.8, -1.5), arrowprops=dict(arrowstyle="->", lw=1.5, color='#16A34A'), fontsize=8.5, fontweight='bold', color='#16A34A')
    ax.annotate('Noise Only', xy=(10.5, -2.0), xytext=(8.8, -2.0), arrowprops=dict(arrowstyle="->", lw=1.5, color='#64748B'), fontsize=8.5, fontweight='bold', color='#64748B')
    
    save_fig(fig, "radar_ca_cfar.png")

def gen_radar_block():
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')
    
    # Blocks
    boxes = [
        ("Pulse\nModulator", 0.5, 3.2, 1.4, 1.0, '#E0E7FF', '#4338CA'),
        ("RF Transmitter\n(Magnetron/Klystron)", 2.4, 3.2, 1.8, 1.0, '#FEE2E2', '#DC2626'),
        ("Duplexer\n(TR Switch)", 4.7, 3.2, 1.3, 1.0, '#FEF3C7', '#D97706'),
        ("RF Mixer\n& LNA", 4.7, 1.4, 1.3, 1.0, '#E0F2FE', '#0284C7'),
        ("Local\nOscillator", 2.6, 1.4, 1.4, 1.0, '#F1F5F9', '#475569'),
        ("IF Amplifier &\nMatched Filter", 6.5, 1.4, 1.6, 1.0, '#DCFCE7', '#16A34A'),
        ("Detector &\nVideo Amp", 8.4, 1.4, 1.3, 1.0, '#F3E8FF', '#7E22CE'),
        ("Radar Display\n(PPI Scope)", 8.4, 3.2, 1.3, 1.0, '#FFEDD5', '#EA580C')
    ]
    for text, x, y, w, h, fc, ec in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=fc, ec=ec, lw=1.5))
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, fontweight='bold', color='#0F172A')
        
    # Antenna
    ax.plot([6.5, 7.2], [3.7, 3.7], color='#D97706', lw=2)
    ax.plot([7.2, 7.2], [3.5, 3.9], color='#0F172A', lw=2)
    # Parabolic horn
    arc = patches.Arc((7.2, 3.7), 1.2, 1.6, angle=0, theta1=-90, theta2=90, color='#0F172A', lw=2.5)
    ax.add_patch(arc)
    ax.text(7.9, 3.7, 'Antenna', ha='left', va='center', fontsize=8.5, fontweight='bold')
    
    # Arrows
    def arrow(x1, y1, x2, y2, c='#0F172A'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.5, color=c))
        
    arrow(1.9, 3.7, 2.4, 3.7)
    arrow(4.2, 3.7, 4.7, 3.7)
    arrow(6.0, 3.7, 6.5, 3.7) # to antenna
    arrow(5.35, 3.2, 5.35, 2.4, '#D97706') # duplexer to mixer
    arrow(4.0, 1.9, 4.7, 1.9) # LO to mixer
    arrow(6.0, 1.9, 6.5, 1.9)
    arrow(8.1, 1.9, 8.4, 1.9)
    arrow(9.05, 2.4, 9.05, 3.2) # video to display
    # trigger line
    ax.plot([1.2, 1.2, 8.4], [3.2, 0.7, 0.7], color='#4338CA', lw=1.2, ls='--')
    ax.plot([8.4, 8.4], [0.7, 3.2], color='#4338CA', lw=1.2, ls='--')
    ax.text(4.8, 0.5, 'Master Synchronizer / Sweep Trigger', ha='center', fontsize=8, color='#4338CA', fontweight='bold')
    
    save_fig(fig, "radar_block_diagram.png")

def gen_mti_block():
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 5)
    ax.axis('off')
    
    boxes = [
        ("STALO\n(Stable Local Osc)", 3.0, 3.6, 1.8, 0.9, '#F1F5F9', '#334155'),
        ("COHO\n(Coherent Osc)", 0.6, 2.2, 1.5, 0.9, '#F1F5F9', '#334155'),
        ("Mixer (Upconv)", 3.0, 2.2, 1.5, 0.9, '#E0F2FE', '#0284C7'),
        ("Power Amp\n(Klystron)", 5.0, 2.2, 1.6, 0.9, '#FEE2E2', '#DC2626'),
        ("Duplexer", 7.1, 2.2, 1.1, 0.9, '#FEF3C7', '#D97706'),
        ("Receiver Mixer", 7.1, 0.8, 1.3, 0.9, '#E0F2FE', '#0284C7'),
        ("Phase Detector", 4.8, 0.8, 1.5, 0.9, '#DCFCE7', '#16A34A'),
        ("Delay Line\nCanceller (T)", 2.4, 0.8, 1.6, 0.9, '#F3E8FF', '#7E22CE'),
        ("MTI Display", 0.5, 0.8, 1.3, 0.9, '#FFEDD5', '#EA580C')
    ]
    for text, x, y, w, h, fc, ec in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=fc, ec=ec, lw=1.5))
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=7.8, fontweight='bold', color='#0F172A')

    # Antenna
    ax.plot([8.2, 8.8], [2.65, 2.65], color='#D97706', lw=2)
    arc = patches.Arc((8.8, 2.65), 1.0, 1.4, angle=0, theta1=-90, theta2=90, color='#0F172A', lw=2.2)
    ax.add_patch(arc)
    ax.text(9.4, 2.65, 'Antenna', va='center', fontsize=8, fontweight='bold')

    def arrow(x1, y1, x2, y2, c='#0F172A'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.4, color=c))

    arrow(3.9, 3.6, 3.75, 3.1) # STALO to up-mixer
    arrow(3.9, 4.05, 8.0, 4.05) # STALO to Rx mixer line
    ax.plot([8.0, 8.0], [4.05, 1.7], color='#0F172A', lw=1.4)
    arrow(8.0, 1.7, 7.75, 1.7)
    
    arrow(2.1, 2.65, 3.0, 2.65) # COHO to up-mixer
    arrow(4.5, 2.65, 5.0, 2.65)
    arrow(6.6, 2.65, 7.1, 2.65)
    arrow(8.2, 2.65, 8.8, 2.65)
    arrow(7.65, 2.2, 7.65, 1.7, '#D97706') # duplexer to rx mixer
    arrow(7.1, 1.25, 6.3, 1.25) # Rx mixer to phase detector
    arrow(4.8, 1.25, 4.0, 1.25) # Phase detector to delay canceller
    arrow(2.4, 1.25, 1.8, 1.25) # to display
    
    # COHO to Phase Detector reference
    ax.plot([1.35, 1.35, 5.5], [2.2, 0.4, 0.4], color='#334155', lw=1.2, ls='--')
    arrow(5.5, 0.4, 5.5, 0.8, '#334155')
    ax.text(3.4, 0.25, 'COHO Reference Phase (f_IF)', ha='center', fontsize=7.5, color='#334155', fontweight='bold')

    save_fig(fig, "radar_mti_block.png")

def gen_fmcw_altimeter():
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    t = np.linspace(0, 4, 1000)
    # Manual triangle function without scipy
    def tri(x):
        return 2 * np.abs(2 * (x - np.floor(x + 0.5))) - 1
    
    f_tx = 2.5 + 1.2 * tri(t)
    f_rx = 2.5 + 1.2 * tri(t - 0.25)
    
    ax.plot(t, f_tx, 'b-', lw=2.2, label='Transmitted Frequency $f_{tx}(t)$')
    ax.plot(t, f_rx, 'r--', lw=2.0, label='Received Frequency $f_{rx}(t - t_d)$')
    
    ax.axvspan(1.25, 1.75, color='#FEF08A', alpha=0.35, label='Beat Frequency Region ($f_b$)')
    ax.annotate('$t_d = 2R/c$', xy=(1.0, 2.5), xytext=(1.25, 2.5),
                arrowprops=dict(arrowstyle='<->', lw=1.5, color='black'),
                fontsize=9, fontweight='bold')
    
    ax.annotate('Beat Freq $f_b = |f_{tx} - f_{rx}|$\n$R = \\frac{c \\cdot f_b}{4 f_m \\Delta f}$',
                xy=(1.5, 2.7), xytext=(2.2, 3.8),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#DC2626'),
                fontsize=9.5, fontweight='bold', bbox=dict(boxstyle='round,pad=0.3', fc='#FEF2F2', ec='#DC2626'))

    ax.set_xlabel('Time (t)', fontsize=10, fontweight='bold')
    ax.set_ylabel('Carrier Frequency (GHz)', fontsize=10, fontweight='bold')
    ax.set_title('FM-CW Radar Triangular Frequency Modulation & Beat Signal Formation', fontsize=10.5, fontweight='bold', color='#1E3A8A')
    ax.grid(True, ls=':', alpha=0.6)
    ax.legend(loc='lower right', fontsize=8.5)
    save_fig(fig, "radar_fmcw_altimeter.png")


# ==================== MICROWAVE & OPTICAL (Liao, Keiser) ====================

def gen_two_cavity_klystron():
    fig, ax = plt.subplots(figsize=(9, 4.0))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Cathode
    ax.add_patch(FancyBboxPatch((0.5, 2.0), 0.8, 1.0, boxstyle="round,pad=0.05", fc='#475569', ec='#1E293B', lw=1.5))
    ax.text(0.9, 2.5, 'Cathode\n(-V0)', ha='center', va='center', color='white', fontsize=7.5, fontweight='bold')

    # Beam line
    ax.fill_between([1.3, 9.5], [2.2, 2.2], [2.8, 2.8], color='#FDE047', alpha=0.7)
    ax.plot([1.3, 9.5], [2.5, 2.5], 'r--', lw=1.2)
    ax.text(4.5, 2.5, 'Electron Bunches Forming along Drift Space (L)', ha='center', va='center', fontsize=8, fontweight='bold', color='#B45309')

    # Buncher Cavity
    ax.add_patch(FancyBboxPatch((2.2, 1.0), 1.2, 3.0, boxstyle="round,pad=0.08", fc='#BAE6FD', ec='#0284C7', lw=1.8))
    ax.text(2.8, 4.2, 'Buncher Cavity\n(RF Input)', ha='center', fontsize=8, fontweight='bold', color='#0369A1')
    ax.text(2.8, 0.6, 'RF Gap\nV1 sin(wt)', ha='center', fontsize=7.5, color='#0284C7', fontweight='bold')

    # Catcher Cavity
    ax.add_patch(FancyBboxPatch((6.8, 1.0), 1.2, 3.0, boxstyle="round,pad=0.08", fc='#BBF7D0', ec='#16A34A', lw=1.8))
    ax.text(7.4, 4.2, 'Catcher Cavity\n(RF Output)', ha='center', fontsize=8, fontweight='bold', color='#15803D')
    ax.text(7.4, 0.6, 'High RF Out\nEfficiency: 58%', ha='center', fontsize=7.5, color='#16A34A', fontweight='bold')

    # Collector
    ax.add_patch(FancyBboxPatch((9.5, 1.8), 1.0, 1.4, boxstyle="round,pad=0.05", fc='#FED7AA', ec='#EA580C', lw=1.5))
    ax.text(10.0, 2.5, 'Collector\nAnode', ha='center', va='center', fontsize=7.5, fontweight='bold', color='#9A3412')

    # Drift Space Bracket
    ax.annotate('', xy=(6.8, 1.6), xytext=(3.4, 1.6), arrowprops=dict(arrowstyle='<->', lw=1.4, color='#334155'))
    ax.text(5.1, 1.35, 'Field-Free Drift Space (L)', ha='center', fontsize=8, fontweight='bold', color='#334155')

    save_fig(fig, "meoc_two_cavity_klystron.png")

def gen_magic_tee():
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.set_xlim(-4, 4)
    ax.set_ylim(-3, 4)
    ax.axis('off')

    # Collinear guide (Port 1 and Port 2)
    ax.add_patch(patches.Rectangle((-3.2, -0.6), 6.4, 1.2, fc='#E2E8F0', ec='#1E293B', lw=2))
    ax.text(-2.5, 0, 'Port 1\n(Collinear)', ha='center', va='center', fontweight='bold', fontsize=8.5)
    ax.text(2.5, 0, 'Port 2\n(Collinear)', ha='center', va='center', fontweight='bold', fontsize=8.5)

    # E-arm (Port 4)
    ax.add_patch(patches.Rectangle((-0.6, 0.6), 1.2, 2.6, fc='#FEE2E2', ec='#DC2626', lw=2))
    ax.text(0, 2.3, 'Port 4 (E-Arm)\nDifference Port ($\Delta$)\n$E_1 - E_2$', ha='center', va='center', fontweight='bold', fontsize=8, color='#991B1B')

    # H-arm (Port 3)
    ax.add_patch(patches.Rectangle((-0.6, -2.6), 1.2, 2.0, fc='#DBEAFE', ec='#2563EB', lw=2))
    ax.text(0, -1.6, 'Port 3 (H-Arm)\nSum Port ($\Sigma$)\n$E_1 + E_2$', ha='center', va='center', fontweight='bold', fontsize=8, color='#1E40AF')

    # Center junction box
    ax.add_patch(patches.Rectangle((-0.6, -0.6), 1.2, 1.2, fc='#FEF08A', ec='#CA8A04', lw=2))
    ax.text(0, 0, 'Junction', ha='center', va='center', fontweight='bold', fontsize=8, color='#854D0E')

    save_fig(fig, "meoc_magic_tee.png")

def gen_fiber_tir():
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis('off')

    # Cladding top
    ax.add_patch(patches.Rectangle((1.5, 2.7), 8.0, 1.0, fc='#E0F2FE', ec='#0284C7', lw=1.5))
    ax.text(5.5, 3.2, 'Cladding (Refractive Index $n_2$)', ha='center', va='center', fontsize=9, fontweight='bold', color='#0369A1')

    # Core
    ax.add_patch(patches.Rectangle((1.5, 1.0), 8.0, 1.7, fc='#FEF9C3', ec='#CA8A04', lw=1.5))
    ax.text(5.5, 1.85, 'Core (Refractive Index $n_1 > n_2$)', ha='center', va='center', fontsize=9.5, fontweight='bold', color='#854D0E')

    # Cladding bot
    ax.add_patch(patches.Rectangle((1.5, 0.0), 8.0, 1.0, fc='#E0F2FE', ec='#0284C7', lw=1.5))
    ax.text(5.5, 0.5, 'Cladding (Refractive Index $n_2$)', ha='center', va='center', fontsize=9, fontweight='bold', color='#0369A1')

    # Ray trace
    ray_x = [0.2, 1.5, 3.8, 6.2, 8.6, 9.5]
    ray_y = [1.2, 1.85, 2.7, 1.0, 2.7, 2.1]
    ax.plot(ray_x, ray_y, color='#DC2626', lw=2.5, label='Guided Light Ray (TIR)')

    # Angles
    ax.annotate(r'$\theta_a$ (Acceptance Angle)', xy=(1.5, 1.85), xytext=(0.1, 2.6),
                arrowprops=dict(arrowstyle='->', lw=1.4, color='#DC2626'), fontsize=8.5, fontweight='bold')
    ax.annotate(r'$\phi \geq \phi_c$ (Critical Angle)', xy=(3.8, 2.7), xytext=(3.2, 3.3),
                arrowprops=dict(arrowstyle='->', lw=1.4, color='#0F172A'), fontsize=8.5, fontweight='bold')

    ax.text(5.5, -0.4, r'Numerical Aperture: $\mathrm{NA} = \sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}$', ha='center', fontsize=9.5, fontweight='bold', color='#1E3A8A')
    save_fig(fig, "meoc_fiber_propagation.png")


# ==================== DIGITAL IMAGE & VIDEO (Gonzalez, Woods) ====================

def gen_jpeg_pipeline():
    fig, ax = plt.subplots(figsize=(9.5, 2.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis('off')

    blocks = [
        ("RGB to\nYCbCr", 0.2, 0.8, 1.2, 1.4, '#E0E7FF', '#4338CA'),
        ("8x8 Block\nPartition", 1.7, 0.8, 1.3, 1.4, '#F1F5F9', '#475569'),
        ("Forward\n2D-DCT", 3.3, 0.8, 1.3, 1.4, '#BAE6FD', '#0284C7'),
        ("Quantization\n(Q Table)", 4.9, 0.8, 1.4, 1.4, '#FEE2E2', '#DC2626'),
        ("Zig-Zag\nScan", 6.6, 0.8, 1.3, 1.4, '#FEF3C7', '#D97706'),
        ("Entropy\nCoding", 8.2, 0.8, 1.4, 1.4, '#DCFCE7', '#16A34A')
    ]
    for text, x, y, w, h, fc, ec in blocks:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06", fc=fc, ec=ec, lw=1.6))
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=7.8, fontweight='bold', color='#0F172A')

    for i in range(len(blocks)-1):
        x1 = blocks[i][1] + blocks[i][3]
        x2 = blocks[i+1][1]
        ax.annotate('', xy=(x2, 1.5), xytext=(x1, 1.5), arrowprops=dict(arrowstyle='->', lw=1.6, color='#0F172A'))

    ax.text(5.6, 2.5, 'Lossy Stage (Irreversible Psycho-Visual Discard)', ha='center', fontsize=8, fontweight='bold', color='#DC2626')
    ax.annotate('', xy=(5.6, 2.25), xytext=(5.6, 2.45), arrowprops=dict(arrowstyle='->', lw=1.2, color='#DC2626'))
    save_fig(fig, "divp_jpeg_flow.png")

def gen_tss_motion():
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.set_xlim(-4.5, 4.5)
    ax.set_ylim(-4.5, 4.5)
    
    # Grid
    ax.grid(True, ls=':', color='#94A3B8')
    
    # Step 1: step=4
    s1_pts = [(0,0), (-4,-4), (-4,0), (-4,4), (0,-4), (0,4), (4,-4), (4,0), (4,4)]
    x1, y1 = zip(*s1_pts)
    ax.scatter(x1, y1, s=90, c='#2563EB', label='Step 1 (S=4, 9 points)', zorder=4)
    
    # Assume best point is (0, -4) -> Step 2: step=2 around (0,-4)
    s2_pts = [(-2,-4), (2,-4), (-2,-2), (0,-2), (2,-2), (-2,-6), (0,-6), (2,-6)]
    # filter points within window
    s2_pts = [(-2,-4), (2,-4), (-2,-2), (0,-2), (2,-2)]
    x2, y2 = zip(*s2_pts)
    ax.scatter(x2, y2, s=90, c='#D97706', label='Step 2 (S=2, 8 points)', zorder=4)
    
    # Step 3: step=1 around (2, -2)
    s3_pts = [(1,-2), (3,-2), (2,-1), (2,-3), (1,-1), (3,-1), (1,-3), (3,-3)]
    x3, y3 = zip(*s3_pts)
    ax.scatter(x3, y3, s=90, c='#16A34A', label='Step 3 (S=1, 8 points)', zorder=4)
    
    # Best point
    ax.scatter([2], [-2], s=180, facecolors='none', edgecolors='#DC2626', lw=2.5, label='Final Motion Vector (MV)', zorder=5)
    
    ax.set_title('Three-Step Search (TSS) Motion Estimation Pattern', fontsize=9.5, fontweight='bold', color='#1E3A8A')
    ax.set_xlabel('Horizontal Displacement (pixels)', fontsize=8.5, fontweight='bold')
    ax.set_ylabel('Vertical Displacement (pixels)', fontsize=8.5, fontweight='bold')
    ax.legend(loc='upper right', fontsize=7.5)
    save_fig(fig, "divp_tss_motion.png")

def gen_quadtree():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 3.8))
    
    # Image space
    ax1.set_xlim(0, 4)
    ax1.set_ylim(0, 4)
    ax1.plot([0, 4, 4, 0, 0], [0, 0, 4, 4, 0], 'k-', lw=2)
    ax1.plot([2, 2], [0, 4], 'k-', lw=1.5)
    ax1.plot([0, 4], [2, 2], 'k-', lw=1.5)
    
    # Sub-divide R4 (bottom right: x: 2..4, y: 0..2)
    ax1.plot([3, 3], [0, 2], 'k--', lw=1.2)
    ax1.plot([2, 4], [1, 1], 'k--', lw=1.2)
    
    ax1.text(1, 3, 'R1', ha='center', va='center', fontsize=11, fontweight='bold', color='#1E40AF')
    ax1.text(3, 3, 'R2', ha='center', va='center', fontsize=11, fontweight='bold', color='#1E40AF')
    ax1.text(1, 1, 'R3', ha='center', va='center', fontsize=11, fontweight='bold', color='#1E40AF')
    ax1.text(2.5, 1.5, 'R41', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#DC2626')
    ax1.text(3.5, 1.5, 'R42', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#DC2626')
    ax1.text(2.5, 0.5, 'R43', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#DC2626')
    ax1.text(3.5, 0.5, 'R44', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#DC2626')
    ax1.set_title('Spatial Partitioning of Image', fontsize=9.5, fontweight='bold')
    ax1.axis('off')

    # Quadtree Graph
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis('off')
    
    # Root
    ax2.add_patch(FancyBboxPatch((4.5, 4.8), 1.0, 0.8, boxstyle="round,pad=0.05", fc='#FEF08A', ec='#CA8A04', lw=1.5))
    ax2.text(5.0, 5.2, 'R', ha='center', va='center', fontweight='bold', fontsize=10)
    
    # Level 1 nodes
    pts_l1 = [(1.5, 3.0, 'R1'), (3.5, 3.0, 'R2'), (5.5, 3.0, 'R3'), (7.5, 3.0, 'R4')]
    for x, y, lab in pts_l1:
        fc = '#FEE2E2' if lab == 'R4' else '#DBEAFE'
        ec = '#DC2626' if lab == 'R4' else '#2563EB'
        ax2.add_patch(FancyBboxPatch((x, y), 0.9, 0.7, boxstyle="round,pad=0.04", fc=fc, ec=ec, lw=1.3))
        ax2.text(x+0.45, y+0.35, lab, ha='center', va='center', fontweight='bold', fontsize=8.5)
        ax2.plot([5.0, x+0.45], [4.8, y+0.7], 'k-', lw=1.2)
        
    # Level 2 under R4
    pts_l2 = [(6.3, 1.0, 'R41'), (7.2, 1.0, 'R42'), (8.1, 1.0, 'R43'), (9.0, 1.0, 'R44')]
    for x, y, lab in pts_l2:
        ax2.add_patch(FancyBboxPatch((x, y), 0.75, 0.6, boxstyle="round,pad=0.03", fc='#DCFCE7', ec='#16A34A', lw=1.2))
        ax2.text(x+0.375, y+0.3, lab, ha='center', va='center', fontweight='bold', fontsize=7.5)
        ax2.plot([7.95, x+0.375], [3.0, y+0.6], 'k--', lw=1.0)
        
    ax2.set_title('Corresponding Quadtree Structure', fontsize=9.5, fontweight='bold')
    save_fig(fig, "divp_quadtree.png")


# ==================== E-WASTE MANAGEMENT (Johri, Fowler) ====================

def gen_ewaste_separation():
    fig, ax = plt.subplots(figsize=(9, 4.0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    boxes = [
        ("Raw E-Waste", 0.5, 3.6, 1.4, 0.9, '#F1F5F9', '#475569'),
        ("Decontamination &\nManual Sorting", 2.3, 3.6, 1.8, 0.9, '#FEF3C7', '#D97706'),
        ("Primary Shredder\n(50-100 mm)", 4.5, 3.6, 1.7, 0.9, '#E0E7FF', '#4338CA'),
        ("Magnetic Cross-Belt\nSeparator", 6.6, 3.6, 1.8, 0.9, '#DBEAFE', '#2563EB'),
        ("Secondary Granulator\n(< 5 mm)", 6.6, 1.8, 1.8, 0.9, '#F3E8FF', '#7E22CE'),
        ("Eddy Current\nSeparator (ECS)", 4.2, 1.8, 1.8, 0.9, '#DCFCE7', '#16A34A'),
        ("Electrostatic Corona\nDensity Table", 1.8, 1.8, 1.9, 0.9, '#FFEDD5', '#EA580C')
    ]
    for text, x, y, w, h, fc, ec in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc=fc, ec=ec, lw=1.5))
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color='#0F172A')

    def arrow(x1, y1, x2, y2, c='#0F172A'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.5, color=c))

    arrow(1.9, 4.05, 2.3, 4.05)
    arrow(4.1, 4.05, 4.5, 4.05)
    arrow(6.2, 4.05, 6.6, 4.05)
    # Output Ferrous
    ax.annotate('Ferrous Metals\n(Iron, Steel)', xy=(9.7, 4.05), xytext=(8.4, 4.05),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#2563EB'), fontsize=7.5, fontweight='bold', color='#1E40AF')
    
    arrow(7.5, 3.6, 7.5, 2.7) # to granulator
    arrow(6.6, 2.25, 6.0, 2.25) # granulator to ECS
    # Output Non-ferrous
    ax.annotate('Non-Ferrous Metals\n(Copper, Aluminum)', xy=(5.1, 0.6), xytext=(5.1, 1.8),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#16A34A'), fontsize=7.5, fontweight='bold', color='#15803D')
    
    arrow(4.2, 2.25, 3.7, 2.25) # ECS to Electrostatic
    # Output plastics & precious dust
    ax.annotate('Plastics / Resin', xy=(2.75, 0.6), xytext=(2.75, 1.8),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='#EA580C'), fontsize=7.5, fontweight='bold', color='#C2410C')

    save_fig(fig, "ewm_mechanical_separation.png")

def gen_epr_loop():
    fig, ax = plt.subplots(figsize=(8.5, 3.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    boxes = [
        ("Producers / Importers\n(EPR Target 70-80%)", 0.6, 3.2, 2.2, 1.1, '#DBEAFE', '#1D4ED8'),
        ("Consumers / Bulk Users\n(Enterprises & Citizens)", 4.0, 3.2, 2.2, 1.1, '#FEF3C7', '#B45309'),
        ("CPCB Online Portal\n(Auditing & EPR Credits)", 7.3, 3.2, 2.1, 1.1, '#F3E8FF', '#6B21A8'),
        ("Authorized Recyclers\n& TSDF Facilities", 4.0, 0.8, 2.2, 1.1, '#DCFCE7', '#15803D'),
        ("Collection Centers /\nPRO Take-Back Logistics", 0.6, 0.8, 2.2, 1.1, '#FFEDD5', '#C2410C')
    ]
    for text, x, y, w, h, fc, ec in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06", fc=fc, ec=ec, lw=1.5))
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, fontweight='bold', color='#0F172A')

    def arrow(x1, y1, x2, y2, lab='', c='#0F172A'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.5, color=c))
        if lab:
            ax.text((x1+x2)/2, (y1+y2)/2 + 0.15, lab, ha='center', fontsize=7.5, fontweight='bold', color=c)

    arrow(2.8, 3.75, 4.0, 3.75, 'Sales / Deployment', '#1D4ED8')
    arrow(5.1, 3.2, 2.8, 1.5, 'End-of-Life Return', '#B45309')
    arrow(2.8, 1.35, 4.0, 1.35, 'Channelization', '#C2410C')
    arrow(6.2, 1.35, 7.8, 3.2, 'Generates EPR Credits', '#15803D')
    arrow(7.3, 3.75, 2.8, 3.75, 'EPR Certificate Settlement', '#6B21A8')

    save_fig(fig, "ewm_epr_cycle.png")


if __name__ == "__main__":
    gen_ca_cfar()
    gen_radar_block()
    gen_mti_block()
    gen_fmcw_altimeter()
    gen_two_cavity_klystron()
    gen_magic_tee()
    gen_fiber_tir()
    gen_jpeg_pipeline()
    gen_tss_motion()
    gen_quadtree()
    gen_ewaste_separation()
    gen_epr_loop()
    print("All professional textbook-style diagrams generated.")
